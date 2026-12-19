
import os
import streamlit as st
import time

from modules.pdf_processor import load_documents
from modules.rag_engine import build_index, retrieve
from modules.ai_assistant import generate_answer, generate_summary
from modules.agent_workflow import (
    recommend_products,
    create_quotation,
    prepare_service_request,
)
from modules.business_data import PRODUCTS


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="BizAssist AI",
    page_icon="🏪",
    layout="wide",
)

st.markdown("""
<style>
.main-header {
    padding: 1.2rem 1.4rem;
    border-radius: 14px;
    background: linear-gradient(110deg, #102a43, #176b87);
    color: white;
    margin-bottom: 1rem;
}
.main-header h1 {
    color: white;
    margin: 0;
}
.main-header p {
    color: #e6f4f7;
    margin: .35rem 0 0 0;
}
.small-note {
    color: #667788;
    font-size: .85rem;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# APPLICATION HEADER
# --------------------------------------------------

st.markdown("""
<div class="main-header">
    <h1>🏪 BizAssist AI</h1>
    <p>
        Small Business Knowledge & Customer Assistance System
        · TechZone Electronics demo
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:
    st.header("TechZone Electronics")

    st.caption(
        "Fictional electronics retailer for hackathon demonstration"
    )

    st.markdown("**Knowledge base**")
    st.write("Six sample business PDFs")

    st.markdown("---")

    st.markdown("**Technology**")
    st.write(
        "RAG · Sentence Transformers · FAISS · Gemini · Streamlit"
    )

    st.markdown("---")

    st.warning(
        "All prices, stock levels and policies are fictional "
        "demonstration data. Confirm details before any real transaction."
    )


# --------------------------------------------------
# LOAD AND CACHE KNOWLEDGE BASE
# --------------------------------------------------

@st.cache_resource(
    show_spinner="Loading business documents and building the RAG search index..."
)
def get_knowledge_index():

    docs = load_documents("knowledge_base")

    if not docs:
        raise RuntimeError(
            "No PDF documents found in the knowledge_base folder."
        )

    return build_index(docs)


try:
    index_data = get_knowledge_index()

    st.success(
        f"Knowledge base ready: {index_data['count']} text sections "
        f"indexed from {index_data['files']} PDF documents."
    )

except Exception as e:
    st.error(f"Could not load the knowledge base: {e}")

    st.info(
        "Check that the PDFs are present in the knowledge_base folder "
        "and that dependencies are installed."
    )

    st.stop()


# --------------------------------------------------
# APPLICATION TABS
# --------------------------------------------------

tabs = st.tabs([
    "💬 Ask the Business Assistant",
    "🔎 Product Finder",
    "🧾 Quotation Agent",
    "🛠️ Customer Support",
    "📚 Knowledge Base",
])


# ==================================================
# TAB 1: BUSINESS ASSISTANT
# ==================================================

with tabs[0]:

    st.subheader("Ask questions about TechZone")

    st.write(
        "Ask about products, specifications, prices, discounts, "
        "warranty, returns or business procedures."
    )

    question = st.text_area(
        "Your question",
        placeholder=(
            "Example: Which laptop would you recommend "
            "for office work under Rs. 160,000?"
        ),
        height=90,
        key="qa_question",
    )

    if st.button(
        "Ask BizAssist",
        type="primary",
        key="ask_btn",
        disabled=not question.strip(),
    ):

        with st.spinner(
            "Searching business documents and generating an answer..."
        ):

            try:
                # Retrieve relevant document sections
                matches = retrieve(
                    question,
                    index_data,
                    top_k=3,
                )

                # Generate answer using Gemini
                answer = generate_answer(
                    question,
                    matches,
                )

                st.markdown("### Answer")
                st.write(answer)

                # Display unique source references
                st.markdown("### Sources retrieved")

                unique_sources = []
                seen_sources = set()

                for item in matches:

                    source_key = (
                        item["source"],
                        item["page"],
                    )

                    if source_key not in seen_sources:
                        seen_sources.add(source_key)
                        unique_sources.append(item)

                for i, item in enumerate(
                    unique_sources,
                    start=1,
                ):

                    with st.expander(
                        f"{i}. {item['source']} — page {item['page']}"
                    ):

                        st.write(item["text"])

            except Exception as e:

                st.error(
                    f"Answer generation failed: {e}"
                )

                st.caption(
                    "Check your Gemini API key in Streamlit Secrets "
                    "or your local secrets configuration."
                )


# ==================================================
# TAB 2: PRODUCT FINDER
# ==================================================

with tabs[1]:

    st.subheader("Smart Product Finder")

    st.write(
        "Describe your needs. The recommendation workflow "
        "filters the catalogue using your requirements."
    )

    purpose = st.selectbox(
        "Main use",
        [
            "Office work",
            "Study",
            "Programming",
            "Home use",
            "General business",
            "Printing",
            "Accessories",
        ],
    )

    budget = st.number_input(
        "Maximum budget (PKR)",
        min_value=0,
        value=160000,
        step=5000,
    )

    ram = st.selectbox(
        "Preferred RAM",
        [
            "Any",
            "8 GB or more",
            "16 GB or more",
        ],
    )

    if st.button(
        "Find suitable products",
        type="primary",
    ):

        try:
            results, explanation = recommend_products(
                purpose,
                int(budget),
                ram,
            )

            st.markdown("### Recommendations")
            st.write(explanation)

            if results:

                st.dataframe(
                    results,
                    use_container_width=True,
                    hide_index=True,
                )

            else:

                st.info(
                    "No products match all selected filters. "
                    "Try increasing the budget or changing the RAM preference."
                )

            st.caption(
                "Recommendations use the sample catalogue. "
                "Confirm availability and final specifications with sales staff."
            )

        except Exception as e:

            st.error(
                f"Product search failed: {e}"
            )


# ==================================================
# TAB 3: QUOTATION AGENT
# ==================================================

with tabs[2]:

    st.subheader("Quotation Agent")

    st.write(
        "Create a draft quotation using the sample product "
        "catalogue and written pricing policy."
    )

    product_options = {
        f"{p['name']} — {p['price_pkr']:,} PKR": p["sku"]
        for p in PRODUCTS
    }

    selected_labels = st.multiselect(
        "Select products",
        list(product_options.keys()),
    )

    quantities = {}

    if selected_labels:

        cols = st.columns(
            min(3, len(selected_labels))
        )

        for i, label in enumerate(selected_labels):

            with cols[i % len(cols)]:

                sku = product_options[label]

                product_name = next(
                    p["name"]
                    for p in PRODUCTS
                    if p["sku"] == sku
                )

                quantities[sku] = st.number_input(
                    f"Quantity: {product_name}",
                    min_value=1,
                    max_value=50,
                    value=1,
                    key=f"qty_{sku}",
                )

    delivery = st.checkbox(
        "Include sample local delivery charge (Rs. 1,000)",
        value=False,
    )

    if st.button(
        "Generate draft quotation",
        type="primary",
        disabled=not selected_labels,
    ):

        try:
    start_time = time.perf_counter()

    quote = create_quotation(
    quantities,
    include_delivery=delivery,
    )

elapsed = time.perf_counter() - start_time
st.caption(f"Quotation calculation time: {elapsed:.3f} seconds")

            st.markdown("### Draft quotation")

            st.dataframe(
                quote["items"],
                use_container_width=True,
                hide_index=True,
            )

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Subtotal",
                f"Rs. {quote['subtotal']:,}",
            )

            c2.metric(
                "Discount",
                f"Rs. {quote['discount']:,}",
            )

            c3.metric(
                "Total",
                f"Rs. {quote['total']:,}",
            )

            st.info(quote["note"])

            st.download_button(
                "Download quotation (CSV)",
                data=quote["csv"],
                file_name="techzone_draft_quotation.csv",
                mime="text/csv",
            )

            st.caption(
                "Draft only. Final price, stock and terms "
                "require human confirmation."
            )

        except Exception as e:

            st.error(
                f"Quotation generation failed: {e}"
            )


# ==================================================
# TAB 4: CUSTOMER SUPPORT
# ==================================================

with tabs[3]:

    st.subheader("Customer Support Assistant")

    issue = st.text_area(
        "Describe the product issue",
        placeholder=(
            "Example: My HP 15s laptop will not turn on."
        ),
        height=90,
    )

    model = st.selectbox(
        "Product model (if known)",
        ["Not sure"] + [
            p["name"] for p in PRODUCTS
        ],
    )

    purchase_date = st.text_input(
        "Purchase date (optional)",
        placeholder="e.g. 10 December 2026",
    )

    if st.button(
        "Prepare support guidance",
        type="primary",
        disabled=not issue.strip(),
    ):

        with st.spinner(
            "Retrieving relevant support and warranty guidance..."
        ):

            try:
                request = prepare_service_request(
                    issue,
                    model,
                    purchase_date,
                    index_data,
                )

                st.markdown("### Suggested next steps")

                st.write(request["guidance"])

                st.markdown("### Draft service request")

                st.code(
                    request["ticket"],
                    language="text",
                )

                st.caption(
                    "This is a draft for staff review, "
                    "not an approved repair, refund or warranty claim."
                )

            except Exception as e:

                st.error(
                    f"Could not prepare support guidance: {e}"
                )


# ==================================================
# TAB 5: KNOWLEDGE BASE
# ==================================================

with tabs[4]:

    st.subheader("Documents in the knowledge base")

    st.write(
        "The assistant searches these reference documents "
        "using semantic retrieval."
    )

    knowledge_folder = "knowledge_base"

    if os.path.isdir(knowledge_folder):

        pdf_files = sorted(
            f for f in os.listdir(knowledge_folder)
            if f.lower().endswith(".pdf")
        )

        if pdf_files:

            for f in pdf_files:

                st.write(
                    "📄 " + f.replace("_", " ").replace(".pdf", "")
                )

        else:

            st.info(
                "No PDF files were found in the knowledge base."
            )

    else:

        st.error(
            "The knowledge_base folder is missing."
        )

    st.markdown("---")

    st.subheader("How RAG works in this application")

    st.markdown("""
    1. PyMuPDF extracts text from the business PDFs.
    2. Text is divided into overlapping chunks.
    3. Sentence Transformers converts chunks into embeddings.
    4. FAISS retrieves relevant chunks for a question.
    5. Gemini generates an answer using the retrieved context.
    """)

    st.info(
        "The recommendation and quotation workflows also call "
        "deterministic Python functions. This provides a simple, "
        "controlled Agentic AI-style workflow with tool execution."
    )
