from langdetect import detect
from deep_translator import GoogleTranslator


def detect_language(text):
    """
    Detect the language of the user's message.
    Returns language code like 'en', 'hi', 'te', 'es'
    """
    try:
        return detect(text)
    except:
        return "en"


def translate_to_english(text):
    """
    Translate any supported language to English.
    """
    lang = detect_language(text)

    if lang == "en":
        return text

    return GoogleTranslator(source="auto", target="en").translate(text)


def translate_from_english(text, target_lang):
    """
    Translate English response back to the user's language.
    """
    if target_lang == "en":
        return text

    return GoogleTranslator(source="en", target=target_lang).translate(text)