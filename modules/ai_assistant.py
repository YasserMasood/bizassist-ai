
import os
import re
import streamlit as st
from google import genai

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

    response = client.models.generate_content(
        model=get_model(),
        contents=prompt
    )

    return response.text or "The AI did not return a text response."


# --------------------------------------------------
# LOCAL PDF-BASED FALLBACK
# --------------------------------------------------

def extractive_pdf_answer(question, matches):
    """
    Creates an answer from retrieved PDF text without
    requiring Gemini or another external AI service.
    """

    if not matches:
        return (
            "The local knowledge base did not return relevant "
            "information for this question. Please try different "
            "wording or check the uploaded PDF documents."
        )

    stop_words = {
        "the", "is", "are", "was", "were", "what", "which",
        "who", "when", "where", "why", "how", "can", "could",
        "would", "should", "does", "do", "did", "has", "have",
        "had", "for", "from", "with", "about", "that", "this",
        "these", "those", "and", "or", "but", "not", "please",
        "tell", "me", "give", "show", "explain", "in", "on",
        "at", "to", "of", "a", "an", "it", "be", "my", "your"
    }

    question_words = set(
        re.findall(r"[a-zA-Z0-9]+", question.lower())
    )

    keywords = {
        word for word in question_words
        if word not in stop_words and len(word) > 1
    }

    candidates = []

    for match in matches:
        source = match.get("source", "Unknown document")
        page = match.get("page", "Unknown")

        text = match.get("text", "")

        if not text:
            continue

        # Clean line breaks and extra spaces.
        cleaned_text = re.sub(r"\s+", " ", text).strip()

        # Split retrieved PDF text into sentences.
        sentences = re.split(
            r"(?<=[.!?])\s+",
            cleaned_text
        )

        for sentence in sentences:
            sentence = sentence.strip()

            if len(sentence) < 20:
                continue

            sentence_words = set(
                re.findall(r"[a-zA-Z0-9]+", sentence.lower())
            )

            overlap = keywords.intersection(sentence_words)

            score = len(overlap)

            # Give a small preference to sentences with more
            # matching question terms.
            if keywords:
                score = score / len(keywords)

            # Include the FAISS similarity score as a small bonus.
            score += match.get("score", 0) * 0.15

            if score > 0:
                candidates.append({
                    "sentence": sentence,
                    "source": source,
                    "page": page,
                    "score": score
                })

    # Sort most relevant sentences first.
    candidates.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    selected = []
    seen = set()

    for item in candidates:
        sentence_key = item["sentence"].lower()

        if sentence_key in seen:
            continue

        seen.add(sentence_key)
        selected.append(item)

        if len(selected) >= 5:
            break

    # If no individual sentence matches the keywords,
    # show the best retrieved PDF passages instead.
    if not selected:
        for match in matches[:3]:
            text = re.sub(
                r"\s+",
                " ",
                match.get("text", "")
            ).strip()

            if text:
                selected.append({
                    "sentence": text[:700],
                    "source": match.get("source", "Unknown document"),
                    "page": match.get("page", "Unknown"),
                    "score": match.get("score", 0)
                })

    if not selected:
        return "No usable text was found in the retrieved PDF documents."

    answer = (
        "**Local PDF-based answer**\n\n"
        "Gemini is currently unavailable or its quota has been "
        "exhausted. The following information has been extracted "
        "directly from your business knowledge-base documents:\n\n"
    )

    for item in selected:
        answer += (
            f"- {item['sentence']} "
            f"[{item['source']}, page {item['page']}]\n\n"
        )

    answer += (
        "Please note: This is an extractive answer from the "
        "available documents, not a newly generated AI response."
    )

    return answer


# --------------------------------------------------
# MAIN BUSINESS ASSISTANT
# --------------------------------------------------

def generate_answer(question, matches):
    context = "\n\n".join(
        f"[Source: {m.get('source', 'Unknown')}, "
        f"page {m.get('page', 'Unknown')}]\n{m.get('text', '')}"
        for m in matches
    )

    prompt = f"""
You are BizAssist AI, the customer and business knowledge assistant
for fictional TechZone Electronics.

Answer the user's question using ONLY the supplied business-document context.

Rules:
- Do not invent product details, prices, stock, discounts,
  warranty terms or policies.
- If the context does not contain the answer, clearly say
  the information is not available.
- Distinguish sample demonstration data from live commercial information.
- Be concise, helpful and professional.
- Cite supporting sources inline using [document name, page number].
- Never claim that an order, payment, refund, repair or
  warranty claim has been approved.

BUSINESS DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}
"""

    try:
        return generate_with_gemini(prompt)

    except Exception:
        # Gemini may be unavailable because of quota,
        # rate limits, network problems or service errors.
        # Use the retrieved PDF information instead.
        return extractive_pdf_answer(question, matches)


# --------------------------------------------------
# DOCUMENT SUMMARY
# --------------------------------------------------

def generate_summary(text):
    prompt = (
        "Summarize the following business document content "
        "in clear bullet points. Do not add facts not present "
        "in the text:\n\n" + text
    )

    try:
        return generate_with_gemini(prompt)

    except Exception:
        # Simple local summary when Gemini is unavailable.
        sentences = re.split(
            r"(?<=[.!?])\s+",
            re.sub(r"\s+", " ", text).strip()
        )

        bullets = [
            sentence.strip()
            for sentence in sentences
            if len(sentence.strip()) > 30
        ]

        if not bullets:
            return "No readable text is available to summarize."

        return (
            "**Local document summary** "
            "(Gemini unavailable)\n\n"
            + "\n".join(f"- {s}" for s in bullets[:10])
        )
