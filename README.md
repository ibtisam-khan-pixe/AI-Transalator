# Language Translator

A simple Streamlit app that translates text between languages using a translation API.

## Project Structure

```
language_translator/
├── app.py
├── translator.py
├── requirements.txt
└── README.md
```

## Why Separate Files?

- `app.py`: Streamlit UI and user interaction flow.
- `translator.py`: Translation logic and API communication.

This separation keeps code cleaner, easier to test, and easier to maintain.

## Setup

1. Install dependencies:
   - `pip install -r requirements.txt`
2. Run the app:
   - `streamlit run app.py`

## App Flow

1. User enters text.
2. User selects source and target language.
3. UI calls translation logic in `translator.py`.
4. Translation logic sends request to translation API.
5. API returns translated text.
6. UI displays translated result.
