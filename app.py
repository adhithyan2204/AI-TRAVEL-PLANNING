import streamlit as st

from rag import TravelRAG

st.set_page_config(page_title="AI Travel Planner", page_icon="🧭")
st.title("🧭 AI Travel Planner")
st.caption("Generative AI + Retrieval-Augmented Generation (FAISS + embeddings + local LLM)")


@st.cache_resource
def load_rag():
    return TravelRAG()


rag = load_rag()

with st.sidebar:
    st.header("Trip details")
    destination = st.selectbox("Destination", rag.destinations())
    budget = st.number_input("Budget (Rs)", 5000, 500000, 25000, step=1000)
    days = st.slider("Duration (days)", 1, 10, 3)
    interests = st.text_input("Interests", "beaches, local food, history")
    go = st.button("Generate itinerary", type="primary")

if go:
    query = f"{interests} attractions stay transport tips in {destination}"
    with st.spinner("Retrieving travel information..."):
        hits = rag.retrieve(query, destination)
    with st.expander("Retrieved context (RAG)"):
        for d, score in hits:
            st.markdown(f"**{d['category']}** (similarity {score:.2f}): {d['text']}")

    with st.spinner("Generating your itinerary (local model, may take a minute)..."):
        prompt = rag.build_prompt(destination, budget, days, interests, hits)
        try:
            st.markdown(rag.generate(prompt))
        except Exception as e:
            st.error(
                "Could not reach the local model. Make sure Ollama is installed and "
                "running, and that you ran:  ollama pull llama3.2\n\n"
                f"Details: {e}"
            )
else:
    st.info("Fill in the trip details in the sidebar and click **Generate itinerary**.")
