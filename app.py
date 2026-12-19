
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
with tabs[0]:
    st.subheader("Ask the Business Assistant")
    st.write(
        "Ask questions about products, specifications, pricing, "
        "discounts, returns and warranty policies."
    )

    question = st.text_area(
        "Enter your question:",
        key="business_question"
    )

    if st.button("Ask Business Assistant", key="ask_business"):
        if not question.strip():
            st.warning("Please enter a question.")
        else:
            try:
                with st.spinner("Searching the business knowledge base..."):
                    start_time = time.perf_counter()

                    # Retrieve relevant information from the PDFs.
                    matches = retrieve(
                        question,
                        index_data,
                        top_k=3
                    )

                    elapsed = time.perf_counter() - start_time

                st.markdown("### Answer")

                # Try generating an AI answer.
                try:
                    with st.spinner("Preparing the answer..."):
                        answer = generate_answer(question, matches)

                    st.markdown(answer)

                except Exception as ai_error:
                    st.warning(
                        "AI answer generation is temporarily unavailable. "
                        "The following information was retrieved directly "
                        "from the business knowledge base."
                    )

                    if matches:
                        for i, match in enumerate(matches, start=1):
                            st.markdown(f"**Knowledge Base Result {i}**")
                            if isinstance(match, dict):
                                st.write(
                                    match.get("text")
                                    or match.get("content")
                                    or str(match)
                                )
                            else:
                                st.write(str(match))
                    else:
                        st.info(
                            "No relevant information was found in the "
                            "business knowledge base."
                        )

                    st.caption(
                        "AI service message: " + str(ai_error)
                    )

                st.caption(
                    f"Knowledge base search time: {elapsed:.2f} seconds"
                )

                if matches:
                    with st.expander("View retrieved knowledge base results"):
                        for i, match in enumerate(matches, start=1):
                            st.write(f"Result {i}")
                            if isinstance(match, dict):
                                st.write(
                                    match.get("text")
                                    or match.get("content")
                                    or str(match)
                                )
                            else:
                                st.write(str(match))

            except Exception as e:
                st.error(
                    "Unable to search the business knowledge base: "
                    + str(e)
                )
# ==================================================
# TAB 2: IMPROVED PRODUCT FINDER
# ==================================================

with tab2:

    st.header("Product Finder")
    st.write(
        "Browse and find electronics using product categories, "
        "budget and relevant specifications."
    )

    # Product categories
    categories = ["All Products"] + sorted(
        set(p["category"] for p in PRODUCTS)
    )

    category = st.selectbox(
        "Select product category",
        categories,
        key="finder_category",
    )

    # Search by name or specification
    search_text = st.text_input(
        "Search product",
        placeholder="Example: HP printer, USB 128GB, Lenovo laptop",
        key="finder_search",
    )

    # Price range
    max_catalogue_price = max(
        p["price_pkr"] for p in PRODUCTS
    )

    col1, col2 = st.columns(2)

    with col1:
        min_price = st.number_input(
            "Minimum price (PKR)",
            min_value=0,
            max_value=int(max_catalogue_price),
            value=0,
            step=1000,
            key="finder_min_price",
        )

    with col2:
        max_price = st.number_input(
            "Maximum price (PKR)",
            min_value=0,
            max_value=int(max_catalogue_price),
            value=int(max_catalogue_price),
            step=1000,
            key="finder_max_price",
        )

    # Category-specific filters
    st.subheader("Additional filters")

    ram_filter = "Any"
    storage_filter = "Any"
    printer_filter = "Any"
    wireless_filter = "Any"
    capacity_filter = "Any"
    monitor_filter = "Any"
    accessory_filter = "Any"
    peripheral_filter = "Any"

    if category == "Laptop":

        col1, col2 = st.columns(2)

        with col1:
            ram_filter = st.selectbox(
                "Minimum RAM",
                ["Any", "8 GB or more", "16 GB or more"],
                key="finder_laptop_ram",
            )

        with col2:
            storage_filter = st.selectbox(
                "Storage",
                ["Any", "512 GB SSD or more"],
                key="finder_laptop_storage",
            )

    elif category == "Printer":

        printer_filter = st.selectbox(
            "Printer technology",
            ["Any", "Laser", "Ink tank"],
            key="finder_printer_type",
        )

        wireless_filter = st.selectbox(
            "Wireless capability",
            ["Any", "Wireless", "Wired only"],
            key="finder_printer_wireless",
        )

    elif category == "Storage":

        capacity_filter = st.selectbox(
            "Minimum storage capacity",
            ["Any", "64 GB or more", "128 GB or more", "1000 GB or more"],
            key="finder_storage_capacity",
        )

    elif category == "Monitor":

        monitor_filter = st.selectbox(
            "Screen size",
            ["Any", "24 inches"],
            key="finder_monitor_size",
        )

    elif category == "Accessory":

        accessory_filter = st.selectbox(
            "Accessory type",
            ["Any"] + sorted(set(
                p.get("accessory_type", "Other")
                for p in PRODUCTS
                if p["category"] == "Accessory"
            )),
            key="finder_accessory_type",
        )

    elif category == "Peripheral":

        peripheral_filter = st.selectbox(
            "Peripheral type",
            ["Any"] + sorted(set(
                p.get("peripheral_type", "Other")
                for p in PRODUCTS
                if p["category"] == "Peripheral"
            )),
            key="finder_peripheral_type",
        )

        wireless_filter = st.selectbox(
            "Connection",
            ["Any", "Wireless", "Wired only"],
            key="finder_peripheral_wireless",
        )

    # Optional use-case filter
    all_uses = sorted(set(
        use
        for p in PRODUCTS
        for use in p.get("use", [])
    ))

    use_filter = st.selectbox(
        "Intended use (optional)",
        ["Any"] + all_uses,
        key="finder_use",
    )

    # Search button
    if st.button(
        "Search Products",
        type="primary",
        key="improved_product_search",
    ):

        if min_price > max_price:
            st.error(
                "Minimum price cannot be greater than maximum price."
            )

        else:

            matches = []

            for product in PRODUCTS:

                # Category filter
                if (
                    category != "All Products"
                    and product["category"] != category
                ):
                    continue

                # Price filter
                if not (
                    min_price <= product["price_pkr"] <= max_price
                ):
                    continue

                # Product name and specification search
                searchable_text = " ".join(
                    str(value)
                    for value in product.values()
                ).lower()

                if (
                    search_text.strip()
                    and search_text.strip().lower() not in searchable_text
                ):
                    continue

                # Intended use
                if (
                    use_filter != "Any"
                    and use_filter not in product.get("use", [])
                ):
                    continue

                # Laptop RAM
                if category == "Laptop":

                    if (
                        ram_filter == "8 GB or more"
                        and product.get("ram_gb", 0) < 8
                    ):
                        continue

                    if (
                        ram_filter == "16 GB or more"
                        and product.get("ram_gb", 0) < 16
                    ):
                        continue

                    if (
                        storage_filter == "512 GB SSD or more"
                        and product.get("storage_gb", 0) < 512
                    ):
                        continue

                # Printer filters
                if category == "Printer":

                    if (
                        printer_filter != "Any"
                        and product.get("printer_type") != printer_filter
                    ):
                        continue

                    if (
                        wireless_filter == "Wireless"
                        and not product.get("wireless", False)
                    ):
                        continue

                    if (
                        wireless_filter == "Wired only"
                        and product.get("wireless", False)
                    ):
                        continue

                # USB and storage capacity
                if category == "Storage":

                    if capacity_filter != "Any":

                        required_capacity = {
                            "64 GB or more": 64,
                            "128 GB or more": 128,
                            "1000 GB or more": 1000,
                        }[capacity_filter]

                        if product.get("capacity_gb", 0) < required_capacity:
                            continue

                # Monitor screen size
                if (
                    category == "Monitor"
                    and monitor_filter == "24 inches"
                    and product.get("screen_size") != 24
                ):
                    continue

                # Accessories
                if (
                    category == "Accessory"
                    and accessory_filter != "Any"
                    and product.get("accessory_type") != accessory_filter
                ):
                    continue

                # Peripherals
                if (
                    category == "Peripheral"
                    and peripheral_filter != "Any"
                    and product.get("peripheral_type") != peripheral_filter
                ):
                    continue

                if category == "Peripheral":

                    if (
                        wireless_filter == "Wireless"
                        and not product.get("wireless", False)
                    ):
                        continue

                    if (
                        wireless_filter == "Wired only"
                        and product.get("wireless", False)
                    ):
                        continue

                matches.append(product)

            # Display results
            st.divider()
            st.subheader("Matching Products")

            if matches:

                st.success(
                    f"Found {len(matches)} matching product(s)."
                )

                result_rows = []

                for p in matches:

                    specifications = []

                    if p["category"] == "Laptop":
                        specifications = [
                            p.get("processor", p.get("cpu", "")),
                            f'{p.get("ram_gb", 0)} GB RAM',
                            p.get("storage", ""),
                            p.get("display", ""),
                        ]

                    elif p["category"] == "Printer":
                        specifications = [
                            p.get("printer_type", ""),
                            ", ".join(p.get("functions", [])),
                            "Wireless" if p.get("wireless") else "Wired",
                            p.get("colour", ""),
                        ]

                    elif p["category"] == "Storage":
                        specifications = [
                            p.get("storage_type", ""),
                            p.get("storage", ""),
                            p.get("connection_type", ""),
                        ]

                    elif p["category"] == "Monitor":
                        specifications = [
                            f'{p.get("screen_size", "")}-inch',
                            p.get("resolution", ""),
                            p.get("panel_type", ""),
                        ]

                    elif p["category"] == "Accessory":
                        specifications = [
                            p.get("accessory_type", ""),
                            p.get("connection_type", ""),
                        ]

                    elif p["category"] == "Peripheral":
                        specifications = [
                            p.get("peripheral_type", ""),
                            p.get("connection_type", ""),
                        ]

                    result_rows.append({
                        "Product": p["name"],
                        "Category": p["category"],
                        "Price (PKR)": f'{p["price_pkr"]:,}',
                        "Specifications": " | ".join(
                            str(s) for s in specifications if s
                        ),
                        "Warranty": p["warranty"],
                        "Demo stock": p["stock_demo"],
                    })

                st.dataframe(
                    result_rows,
                    use_container_width=True,
                    hide_index=True,
                )

                st.caption(
                    "Prices and stock are fictional demonstration data. "
                    "Confirm availability and compatibility before purchase."
                )

            else:
                st.warning(
                    "No products match your filters. "
                    "Try changing the category, budget or specifications."
                )

    else:
        st.info(
            "Choose your category and filters, then click Search Products."
        )

        st.caption(
            f"The catalogue currently contains {len(PRODUCTS)} products."
        )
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
