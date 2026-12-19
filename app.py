
import time
from pathlib import Path

import streamlit as st

from modules.pdf_processor import load_documents
from modules.rag_engine import build_index, retrieve
from modules.ai_assistant import generate_answer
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

st.title("🏪 BizAssist AI")
st.subheader("Small Business Knowledge & Customer Assistance System")

st.info(
    "Demonstration application for TechZone Electronics. "
    "All products, prices, stock and policies are fictional sample data."
)


# --------------------------------------------------
# KNOWLEDGE BASE
# Load only when a user asks a knowledge/support
# question. This prevents quotation calculations
# from waiting for the embedding model.
# --------------------------------------------------

@st.cache_resource(show_spinner="Loading business knowledge base...")
def get_knowledge_index():
    documents = load_documents("knowledge_base")
    index_data = build_index(documents)
    return index_data

# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def get_product_uses():
    """Collect use-case options from the product catalogue."""
    uses = set()

    for product in PRODUCTS:
        product_uses = product.get("use", [])

        if isinstance(product_uses, str):
            uses.add(product_uses)
        else:
            uses.update(product_uses)

    return sorted(uses)


def get_source_label(match):
    """Create a readable source label from a retrieved result."""
    if isinstance(match, dict):
        source = (
            match.get("source")
            or match.get("filename")
            or match.get("file")
            or "Knowledge base"
        )

        page = match.get("page")

        if page is not None:
            return f"{source} — Page {page}"

        return str(source)

    return str(match)


# --------------------------------------------------
# APPLICATION TABS
# --------------------------------------------------

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "💬 Business Assistant",
        "🔎 Product Finder",
        "🧾 Quotation Agent",
        "🛠️ Customer Support",
        "📚 Knowledge Base",
    ]
)


# ==================================================
# TAB 1: BUSINESS ASSISTANT
# ==================================================

with tab1:

    st.header("Ask the Business Assistant")

    st.write(
        "Ask questions about products, specifications, "
        "pricing, discounts, returns and warranty policies."
    )

    question = st.text_area(
        "Enter your question:",
        placeholder="Example: What is the warranty period for laptops?",
        key="business_question",
    )

    if st.button("Get Answer", key="ask_business_button"):

        if not question.strip():
            st.warning("Please enter a question.")

        else:
            try:
                with st.spinner("Searching business documents and preparing an answer..."):

                    index_data = get_knowledge_index()

                    matches = retrieve(
                        question,
                        index_data,
                        top_k=3,
                    )

                    answer = generate_answer(
                        question,
                        matches,
                    )

                st.subheader("Answer")
                st.write(answer)

                st.subheader("Sources")

                if matches:
                    source_labels = list(
                        dict.fromkeys(
                            get_source_label(match)
                            for match in matches
                        )
                    )

                    for source in source_labels:
                        st.write(f"- {source}")
                else:
                    st.write("No source references were returned.")

            except Exception as e:
                st.error(f"Unable to answer your question: {e}")


# ==================================================
# TAB 2: PRODUCT FINDER
# ==================================================

with tab2:

    st.header("Product Finder")

    st.write(
        "Find suitable products based on your intended use, "
        "budget and RAM requirement."
    )

    available_uses = get_product_uses()

    if not available_uses:
        st.warning("No product use categories are available.")

    else:

        purpose = st.selectbox(
            "What will you use the product for?",
            available_uses,
        )

        budget = st.number_input(
            "Maximum budget (PKR)",
            min_value=0,
            value=160000,
            step=5000,
        )

        ram_preference = st.selectbox(
            "RAM requirement",
            [
                "Any",
                "8 GB or more",
                "16 GB or more",
            ],
        )

        if st.button("Find Products", key="find_products_button"):

            try:
                rows, explanation = recommend_products(
                    purpose,
                    int(budget),
                    ram_preference,
                )

                st.subheader("Search Results")
                st.write(explanation)

                if rows:
                    st.dataframe(
                        rows,
                        use_container_width=True,
                        hide_index=True,
                    )
                else:
                    st.info(
                        "Try increasing your budget or selecting "
                        "another intended use."
                    )

            except Exception as e:
                st.error(f"Product search failed: {e}")


# ==================================================
# TAB 3: QUOTATION AGENT
# ==================================================

with tab3:

    st.header("Quotation Agent")

    st.write(
        "Select products and quantities to prepare a draft quotation. "
        "The calculation uses the sample catalogue and pricing rules."
    )

    st.caption(
        "Sample policy: 3% discount on product subtotal of "
        "Rs. 200,000 or more. Optional delivery: Rs. 1,000."
    )

    quantities = {}

    st.subheader("Select Products")

    for product in PRODUCTS:

        sku = product["sku"]
        product_name = product["name"]
        price = product["price_pkr"]

        quantity = st.number_input(
            f"{product_name} — Rs. {price:,}",
            min_value=0,
            max_value=100,
            value=0,
            step=1,
            key=f"quantity_{sku}",
        )

        if quantity > 0:
            quantities[sku] = quantity

    delivery = st.checkbox(
        "Include sample delivery charge (Rs. 1,000)",
        value=False,
    )

    if st.button("Generate Quotation", key="generate_quotation_button"):

        if not quantities:
            st.warning("Please select at least one product.")

        else:

            try:
                # Measure only the quotation calculation.
                start_time = time.perf_counter()

                quote = create_quotation(
                    quantities,
                    include_delivery=delivery,
                )

                elapsed = time.perf_counter() - start_time

                st.success("Draft quotation generated successfully.")

                st.caption(
                    f"Quotation calculation time: {elapsed:.4f} seconds"
                )

                st.subheader("Quotation Details")

                if quote["items"]:
                    st.dataframe(
                        quote["items"],
                        use_container_width=True,
                        hide_index=True,
                    )

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "Subtotal",
                        f"Rs. {quote['subtotal']:,}",
                    )

                with col2:
                    st.metric(
                        "Discount",
                        f"Rs. {quote['discount']:,}",
                    )

                with col3:
                    st.metric(
                        "Delivery",
                        f"Rs. {quote['delivery']:,}",
                    )

                st.divider()

                st.subheader(
                    f"Total: Rs. {quote['total']:,}"
                )

                st.info(quote["note"])

                if quote["csv"]:
                    st.download_button(
                        label="Download Quotation Items (CSV)",
                        data=quote["csv"],
                        file_name="bizassist_quotation.csv",
                        mime="text/csv",
                    )

            except Exception as e:
                st.error(f"Quotation failed: {e}")


# ==================================================
# TAB 4: CUSTOMER SUPPORT
# ==================================================

with tab4:

    st.header("Customer Support Assistant")

    st.write(
        "Prepare a draft response and service request "
        "using the sample business knowledge base."
    )

    product_names = [
        product["name"]
        for product in PRODUCTS
    ]

    model = st.selectbox(
        "Select product:",
        product_names,
    )

    purchase_date = st.text_input(
        "Purchase date (optional)",
        placeholder="Example: 10 December 2026",
    )

    issue = st.text_area(
        "Describe the customer's issue:",
        placeholder="Example: The laptop is not charging properly.",
        key="customer_issue",
    )

    if st.button("Prepare Support Request", key="support_button"):

        if not issue.strip():
            st.warning("Please describe the customer's issue.")

        else:

            try:
                with st.spinner(
                    "Searching policies and preparing support guidance..."
                ):

                    index_data = get_knowledge_index()

                    request = prepare_service_request(
                        issue,
                        model,
                        purchase_date,
                        index_data,
                    )

                st.subheader("Customer Support Guidance")
                st.write(request["guidance"])

                st.subheader("Draft Service Request")

                st.text_area(
                    "Service request",
                    value=request["ticket"],
                    height=220,
                )

                st.info(
                    "This is a draft only. Staff must review it "
                    "before making any warranty or service decision."
                )

                st.download_button(
                    label="Download Service Request",
                    data=request["ticket"],
                    file_name="bizassist_service_request.txt",
                    mime="text/plain",
                )

            except Exception as e:
                st.error(f"Customer support request failed: {e}")


# ==================================================
# TAB 5: KNOWLEDGE BASE
# ==================================================

with tab5:

    st.header("Business Knowledge Base")

    st.write(
        "The following PDF documents provide the business "
        "information used by the assistant."
    )

    knowledge_folder = Path("knowledge_base")

    if knowledge_folder.exists():

        pdf_files = sorted(
            knowledge_folder.glob("*.pdf")
        )

        if pdf_files:

            for pdf_file in pdf_files:
                st.write(f"📄 {pdf_file.name}")

        else:
            st.warning("No PDF documents were found.")

    else:
        st.error("The knowledge_base folder was not found.")

    st.divider()

    st.caption(
        "BizAssist AI | TechZone Electronics | "
        "Fictional hackathon demonstration"
    )
