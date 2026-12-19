import csv
import io
from modules.business_data import PRODUCTS
from modules.rag_engine import retrieve
from modules.ai_assistant import generate_answer

def recommend_products(purpose, budget, ram_preference):
    matches = []
    for p in PRODUCTS:
        if p["price_pkr"] > budget:
            continue
        if purpose not in p["use"]:
            continue
        if ram_preference == "8 GB or more" and p["category"] == "Laptop" and p["ram_gb"] < 8:
            continue
        if ram_preference == "16 GB or more" and p["category"] == "Laptop" and p["ram_gb"] < 16:
            continue
        matches.append(p)
    matches.sort(key=lambda p: (p["category"] != "Laptop", -p["ram_gb"], p["price_pkr"]))
    rows = [{
        "Product": p["name"],
        "Category": p["category"],
        "Price (PKR)": f"{p['price_pkr']:,}",
        "RAM": f"{p['ram_gb']} GB" if p["ram_gb"] else "N/A",
        "Storage": p["storage"],
        "Warranty": p["warranty"],
        "Demo stock": p["stock_demo"]
    } for p in matches[:5]]
    explanation = (
        f"I searched the TechZone sample catalogue for {purpose.lower()} products within Rs. {budget:,}. "
        "The options below match the selected filters. Stock is static demonstration data and must be confirmed."
        if rows else "No catalogue products match all selected filters. Try a higher budget or a different use case."
    )
    return rows, explanation

def create_quotation(quantities, include_delivery=False):
    items=[]
    subtotal=0
    for sku, qty in quantities.items():
        product=next((p for p in PRODUCTS if p["sku"]==sku),None)
        if not product:
            continue
        qty=int(qty)
        line=product["price_pkr"]*qty
        subtotal += line
        items.append({
            "SKU":sku,
            "Product":product["name"],
            "Unit price (PKR)":f"{product['price_pkr']:,}",
            "Quantity":qty,
            "Line total (PKR)":f"{line:,}"
        })
    discount = round(subtotal*0.03) if subtotal >= 200000 else 0
    delivery=1000 if include_delivery else 0
    total=subtotal-discount+delivery
    output=io.StringIO()
    if items:
        writer=csv.DictWriter(output,fieldnames=list(items[0].keys()))
        writer.writeheader()
        writer.writerows(items)
    return {
        "items":items,
        "subtotal":subtotal,
        "discount":discount,
        "delivery":delivery,
        "total":total,
        "csv":output.getvalue(),
        "note":(
            f"Sample pricing policy applied: {'3% discount eligible' if discount else 'No discount: product subtotal is below Rs. 200,000'}; "
            f"delivery shown separately as Rs. {delivery:,}. This is a draft quotation. "
            "Prices, stock and terms require confirmation by a human sales representative."
        )
    }

def prepare_service_request(issue, model, purchase_date, index_data):
    query = f"Troubleshooting instructions warranty return service process for {model}. Customer issue: {issue}"
    matches = retrieve(query, index_data, top_k=5)
    guidance = generate_answer(
        "Please provide safe, documented troubleshooting and warranty guidance for this customer issue: " + issue,
        matches
    )
    ticket = (
        "TECHZONE ELECTRONICS — DRAFT SERVICE REQUEST\n"
        f"Product model: {model}\n"
        f"Purchase date: {purchase_date or 'Not provided'}\n"
        f"Reported issue: {issue}\n"
        "Status: Draft — pending human staff review\n"
        "Customer contact details: To be collected securely by authorized staff.\n"
    )
    return {"guidance":guidance,"ticket":ticket}
