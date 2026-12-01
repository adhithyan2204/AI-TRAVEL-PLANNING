<<<<<<< HEAD
# AI-TRAVEL-PLANNING
=======
# AI Travel Planner Using Generative AI and RAG

## Project overview
This application accepts a destination, total budget, trip duration and travel interests. It creates a personalized itinerary using Retrieval-Augmented Generation (RAG).

## Architecture
1. Travel knowledge is loaded from `travel_data.json`.
2. Sentence Transformers (`all-MiniLM-L6-v2`) converts travel text into embeddings.
3. FAISS stores the vectors and performs semantic similarity search.
4. The most relevant destination-specific chunks are added to a prompt.
5. Google Gemini (`gemini-2.5-flash`) generates the itinerary from the retrieved context.

## Project files
- `app.py` - Streamlit user interface
- `rag.py` - embedding, FAISS retrieval, prompt creation and Gemini call
- `travel_data.json` - sample travel knowledge for Goa, Jaipur and Munnar
- `requirements.txt` - Python dependencies
- `.env.example` - example environment variable file
- `.gitignore` - excludes secrets and generated files

## Setup (Windows / PyCharm)
Open the project folder in PyCharm, then run these commands in its terminal:

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Create a Gemini API key at https://aistudio.google.com/apikey.

You can either paste the key into the Gemini API key field in the Streamlit sidebar, or create a `.env` file based on `.env.example` and set `GEMINI_API_KEY`. If using `.env`, install python-dotenv and add `from dotenv import load_dotenv; load_dotenv()` near the top of `app.py`, or set the environment variable in your terminal. Do not commit or share your real API key.

Run the app:

```bash
streamlit run app.py
```

## Add more destinations
Add records to `travel_data.json` using this structure:

```json
{
  "destination": "Destination name",
  "category": "attractions",
  "text": "Relevant destination information..."
}
```

Supported sample categories are attractions, accommodation, transport and tips. Add reliable, current information before using the system for real travel decisions.

## Notes
- The included knowledge base is a small demonstration dataset, not live travel data.
- Prices and travel details may change. Verify important details before booking.
- Gemini API usage may be subject to Google account, region, billing and quota limits.
>>>>>>> 03745fa (Initial commit)
