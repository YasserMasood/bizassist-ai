import time
import os
import streamlit as st
from google import genai
from google.genai import types

DEFAULT_MODEL = "gemini-3.8-flash"

def get_api_key():
    try:
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return os.getenv("GEMINI_API_KEY")

def get_model():
    try:
        return st.secrets.get("GEMINI_MODEL", DEFAULT_MODEL)
    except Exception:
        return os.getenv("GEMINI_MODEL", DEFAULT_MODEL)




def generate_with_gemini(prompt):
    key = get_api_key()

    if not key:
        raise RuntimeError(
            "Gemini API key not found. Check Streamlit Cloud Secrets."
        )

    client = genai.Client(api_key=key)

    # Try up to 3 times for temporary service errors
    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model=get_model(),
                contents=prompt
            )

            return response.text or "The AI did not return a text response."

        except Exception as exc:
            error_text = str(exc).lower()
            error_code = getattr(exc, "code", None)

            temporary_error = (
                error_code in (429, 500, 503, 504)
                or "503" in error_text
                or "429" in error_text
                or "high demand" in error_text
                or "unavailable" in error_text
                or "resource exhausted" in error_text
            )

            if not temporary_error or attempt == 2:
                raise

            # Wait 2 seconds, then 4 seconds before retrying
            time.sleep(2 ** (attempt + 1))

    raise RuntimeError("Gemini could not process the request.")


def generate_answer(question, matches):
    context = "\n\n".join(
        f"[Source: {m['source']}, page {m['page']}]\n{m['text']}"
        for m in matches
    )

    prompt = f"""
You are BizAssist AI, the customer and business knowledge assistant for fictional TechZone Electronics.
Answer the user's question using ONLY the supplied business-document context.

Rules:
- Do not invent product details, prices, stock, discounts, warranty terms or policies.
- If the context does not contain the answer, clearly say the information is not available.
- Distinguish sample demonstration data from live commercial information.
- Be concise, helpful and professional.
- Cite supporting sources inline using [document name, page number].
- Never claim that an order, payment, refund, repair or warranty claim has been approved.

BUSINESS DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}
"""

    return generate_with_gemini(prompt)


def generate_summary(text):
    prompt = (
        "Summarize the following business document content in clear bullet points. "
        "Do not add facts not present in the text:\n\n" + text
    )
    return generate_with_gemini(prompt)
