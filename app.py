import streamlit as st
from gtts import gTTS
import io

from translator import LANGUAGES, translate_text


def main() -> None:
    st.set_page_config(page_title="Language Translator", page_icon="🌐")
    st.title("🌐 Language Translator")
    st.write("Translate text between languages using Google translation service.")

    user_text = st.text_area("Enter text", height=180, placeholder="Type text to translate...")

    col1, col2 = st.columns(2)
    with col1:
        source_language_name = st.selectbox("Source Language", list(LANGUAGES.keys()), index=0)
    with col2:
        target_language_name = st.selectbox("Target Language", list(LANGUAGES.keys()), index=1)

    source_language = LANGUAGES[source_language_name]
    target_language = LANGUAGES[target_language_name]

    if st.button("Translate", type="primary"):
        if not user_text.strip():
            st.warning("Please enter text before translating.")
            return
        if source_language == target_language and source_language != "auto":
            st.warning("Source and target languages cannot be the same.")
            return

        try:
            with st.spinner("Translating..."):
                translated_text = translate_text(
                    text=user_text.strip(),
                    source_lang=source_language,
                    target_lang=target_language,
                )
            st.success("Translation complete.")
            st.text_area("Translated Text", translated_text, height=180, key="translated_output")
            st.download_button(
                "Download translated text",
                data=translated_text,
                file_name="translated_text.txt",
                mime="text/plain",
            )
            st.caption("Use Ctrl+C on the output box, or download as a text file.")

            if st.checkbox("Enable text-to-speech"):
                tts_lang = target_language if target_language != "auto" else "en"
                speech = gTTS(text=translated_text, lang=tts_lang)
                buffer = io.BytesIO()
                speech.write_to_fp(buffer)
                buffer.seek(0)
                st.audio(buffer.read(), format="audio/mp3")
        except Exception as exc:
            st.error(f"API request failed: {exc}")
            st.info("Check internet connection or try again in a few seconds.")


if __name__ == "__main__":
    main()
