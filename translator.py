from deep_translator import GoogleTranslator


LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Hindi": "hi",
    "Urdu": "ur",
    "Arabic": "ar",
    "Chinese": "zh",
    "Japanese": "ja",
}


def translate_text(
    text: str,
    source_lang: str,
    target_lang: str,
) -> str:
    translated = GoogleTranslator(source=source_lang, target=target_lang).translate(text)
    if not translated:
        raise ValueError("Google translation returned empty text.")
    return translated