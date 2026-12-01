"""RAG pipeline: embeddings -> FAISS index -> semantic retrieval -> LLM itinerary."""
import os

import faiss
from sentence_transformers import SentenceTransformer

EMBED_MODEL = "all-MiniLM-L6-v2"
LLM_MODEL = "llama3.2"

from destinations import DESTINATIONS

# Build one text chunk per destination per category.
LABELS = {"attractions": "attractions", "stay": "accommodation",
          "transport": "transport", "tips": "tips"}
DOCS = [
    {"destination": place, "category": LABELS[key],
     "text": f"{place} {LABELS[key]}: {text}"}
    for place, info in DESTINATIONS.items()
    for key, text in info.items()
]


class TravelRAG:
    def __init__(self):
        self.docs = DOCS
        self.encoder = SentenceTransformer(EMBED_MODEL)
        vectors = self.encoder.encode(
            [d["text"] for d in self.docs], normalize_embeddings=True
        ).astype("float32")
        self.index = faiss.IndexFlatIP(vectors.shape[1])  # cosine via inner product
        self.index.add(vectors)

    def destinations(self):
        return sorted({d["destination"] for d in self.docs})

    def retrieve(self, query, destination, k=4):
        q = self.encoder.encode([query], normalize_embeddings=True).astype("float32")
        scores, ids = self.index.search(q, len(self.docs))
        hits = [
            (self.docs[i], float(s))
            for s, i in zip(scores[0], ids[0])
            if self.docs[i]["destination"] == destination
        ]
        return hits[:k]

    def build_prompt(self, destination, budget, days, interests, context_docs):
        context = "\n".join(f"- [{d['category']}] {d['text']}" for d, _ in context_docs)
        return f"""You are an expert travel planner. Use ONLY the retrieved context for facts and prices;
if something is missing, say it is an estimate.

Traveller request:
- Destination: {destination}
- Total budget: Rs {budget}
- Duration: {days} days
- Interests: {interests}

Retrieved context:
{context}

Produce:
1. Day-wise itinerary (morning / afternoon / evening)
2. Estimated expense breakdown (stay, food, transport, activities) and whether it fits the budget
3. Top attraction recommendations
4. Accommodation suggestions matching the budget
5. Practical travel tips"""

    def generate(self, prompt):
        import ollama

        resp = ollama.chat(model=LLM_MODEL,
                           messages=[{"role": "user", "content": prompt}])
        return resp["message"]["content"]
