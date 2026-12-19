# Product Requirements Document (PRD)
## BizAssist AI – Small Business Knowledge & Customer Assistance System

**Demonstration business:** TechZone Electronics (fictional)  
**Version:** 1.0  
**Project type:** AI application hackathon project

### 1. Overview
BizAssist AI helps a small business answer customer questions using its own product catalogue, specifications, pricing rules, FAQs, return/warranty policy and operating procedures. It uses RAG for document-grounded answers and controlled Python tools for selected business workflows.

### 2. Problem
Small businesses often keep product and policy information in separate documents. Staff spend time answering repetitive questions, comparing products and preparing quotations. Customers may receive inconsistent answers when information is not centralized.

### 3. Proposed solution
A Streamlit web application that indexes business PDFs, retrieves relevant content for customer questions, and offers product filtering, draft quotation generation and support-request preparation.

### 4. Target users
- Small retail business owners
- Sales and customer-service staff
- Customers seeking product and policy information

### 5. Functional requirements
- FR-01: Load and process PDF documents from the knowledge_base folder.
- FR-02: Extract text and split it into overlapping chunks.
- FR-03: Generate embeddings and index them in FAISS.
- FR-04: Retrieve relevant passages for user questions.
- FR-05: Generate answers using Gemini with retrieved context.
- FR-06: Display source document and page references.
- FR-07: Filter products by category/use, budget and RAM.
- FR-08: Generate draft quotations from structured catalogue data.
- FR-09: Apply the documented sample discount rule accurately.
- FR-10: Retrieve support/warranty information and prepare a draft service request.

### 6. Non-functional requirements
- Simple browser-based interface.
- API key stored in Streamlit Secrets, not source code.
- Clear error handling when API access is unavailable.
- Answers should disclose when information is missing.
- No claims that orders, payments, refunds or warranty approvals have been completed.

### 7. Technology stack
- Python
- Streamlit
- Google Gemini API (`google-genai`)
- PyMuPDF
- Sentence Transformers (`all-MiniLM-L6-v2`)
- FAISS
- GitHub
- Streamlit Community Cloud

### 8. Architecture
PDFs → text extraction → chunking → embeddings → FAISS vector index → retrieval → Gemini generation. Structured Python functions execute product filtering, quotation calculations and draft service request creation.

### 9. Scope
**Included:** six sample PDFs, RAG Q&A, source references, product finder, quotation workflow, support guidance, deployment.

**Excluded from hackathon MVP:** real inventory integration, payment processing, customer accounts, live order placement, OCR, external CRM integration and automated warranty approval.

### 10. Financial requirements
Planned cost: USD 0 using free/open-source Python packages, GitHub free tier, Streamlit Community Cloud free tier and Gemini API free quota where available. Internet, API quota and hosting restrictions apply. No guarantee of unlimited free usage.

### 11. Risks and mitigations
- Hallucinated answers: restrict generation to retrieved context and require missing-information disclosure.
- Stale prices/stock: label all data as fictional static demo data.
- API quota/model access: keep model configurable through secrets.
- Deployment build time: deploy early and keep a fallback local demo.
- Unsafe support advice: provide only documented safe guidance and escalate sensitive cases to staff.

### 12. Success criteria
- All six PDFs load and are indexed.
- User can ask a question and receive a source-grounded response.
- Product finder returns matching catalogue records.
- Quotation calculations match the sample pricing policy.
- Support workflow produces a draft service request.
- Application is accessible via a deployed Streamlit URL.
