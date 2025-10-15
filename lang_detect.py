"""
Detect text language between Hindi and English using langdetect.
"""
from langdetect import detect_langs

def detect_lang_from_text(text: str):
    if not text or not text.strip():
        return "en"
    try:
        langs = detect_langs(text)
        if not langs:
            return "en"
        top = langs[0]
        if top.lang == "hi" and top.prob >= 0.5:
            return "hi"
        if top.lang == "en" and top.prob >= 0.5:
            return "en"
        # fallback: Devanagari characters indicate Hindi
        if any("\u0900" <= ch <= "\u097F" for ch in text):
            return "hi"
    except Exception:
        pass
    return "en"
"""
Detect text language between Hindi and English using langdetect.
"""
from langdetect import detect_langs

def detect_lang_from_text(text: str):
    if not text or not text.strip():
        return "en"
    try:
        langs = detect_langs(text)
        if not langs:
            return "en"
        top = langs[0]
        if top.lang == "hi" and top.prob >= 0.5:
            return "hi"
        if top.lang == "en" and top.prob >= 0.5:
            return "en"
        # fallback: Devanagari characters indicate Hindi
        if any("\u0900" <= ch <= "\u097F" for ch in text):
            return "hi"
    except Exception:
        pass
    return "en"

