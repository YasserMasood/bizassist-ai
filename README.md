# BizAssist AI – Small Business Knowledge & Customer Assistance System

BizAssist AI is a hackathon demonstration application for a fictional electronics retailer, **TechZone Electronics**. It combines Retrieval-Augmented Generation (RAG) with controlled Python tool workflows for product recommendations, draft quotations and customer support.

> All product details, prices, inventory and policies are fictional demonstration data. They are not live offers or real retailer policies.

## Features

1. **Ask the Business Assistant** – semantic retrieval over six business PDFs, followed by a Gemini answer with source document/page references.
2. **Product Finder** – filters a structured sample catalogue by intended use, budget and RAM.
3. **Quotation Agent** – calculates line totals, applies the sample discount rule and optionally adds sample delivery.
4. **Customer Support** – retrieves relevant warranty/procedure information and prepares a draft service request.
5. **Knowledge Base** – displays the documents and explains the RAG pipeline.

## Architecture

PDF files → PyMuPDF text extraction → chunking → Sentence Transformers embeddings → FAISS similarity search → retrieved context → Gemini response.

The product finder, quotation and service request functions are controlled Python tools. This is a deliberately limited agentic workflow: it uses defined business actions rather than unrestricted autonomous execution.

## Run locally on Windows

### 1. Install Python
Use Python 3.10 or 3.11 (64-bit).

### 2. Extract this ZIP
Open the `BizAssist_AI` folder in VS Code or Command Prompt.

### 3. Create a virtual environment
```bash
py -3.11 -m venv .venv
.venv\Scripts\activate
```

### 4. Install dependencies
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The first run downloads the embedding model `all-MiniLM-L6-v2`. Internet is required for this initial download and for Gemini API calls.

### 5. Add your Gemini API key
Create a file named `.streamlit/secrets.toml` (copy `.streamlit/secrets.toml.example`) and enter:
```toml
GEMINI_API_KEY = "YOUR_REAL_API_KEY"
GEMINI_MODEL = "gemini-3.8-flash"
```
Get an API key from Google AI Studio. Never upload `secrets.toml` to GitHub.

If the configured model is unavailable to your account, change `GEMINI_MODEL` to a model currently enabled for your API key.

### 6. Run the app
```bash
streamlit run app.py
```
Open the local URL shown in the terminal, usually http://localhost:8501.

## Deploy on Streamlit Community Cloud

1. Create a GitHub repository named `bizassist-ai`.
2. Upload the contents of this folder (not the ZIP file itself).
3. Open Streamlit Community Cloud and connect your GitHub repository.
4. Set the main file path to `app.py`.
5. In the app's Secrets settings, add:
```toml
GEMINI_API_KEY = "YOUR_REAL_API_KEY"
GEMINI_MODEL = "gemini-3.8-flash"
```
6. Deploy. The first build may take several minutes because Python packages and the embedding model need to install/download.

## Sample demonstration questions

- Which laptops have 16 GB RAM?
- Which laptop would you recommend for office work under Rs. 160,000?
- What is the warranty period for the HP 15s?
- Is the USB-C charger compatible with every laptop?
- What discount is available for an order above Rs. 200,000?
- What is the return process?

## Important limitations

- Sample stock figures are static and are not connected to an inventory system.
- Prices and policies are fictional.
- The quotation is a draft and does not place an order or process payment.
- The service request is a draft and does not approve a warranty claim.
- Scanned/image-only PDFs are not OCR processed in this version.
- Gemini API access, model names and free quotas depend on Google's current availability and account settings.
