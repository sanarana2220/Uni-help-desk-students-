# University Help Desk (RAG)

A Streamlit chatbot that answers questions from university policy documents,
using FAISS for search and Groq for answers. Users can only ask questions.

## Run locally
1. pip install -r requirements.txt
2. Create .streamlit/secrets.toml containing: GROQ_API_KEY = "your-key"
3. streamlit run app.py

## Deploy on Streamlit Cloud
1. Push these files to GitHub.
2. Create a new app and choose app.py as the main file.
3. Add GROQ_API_KEY in the app's Secrets.

## Updating policies
Rebuild the vector store in Colab, then push the new vector_store folder.
Staff-only documents are excluded and must not be committed.
