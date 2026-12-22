# Shop Assistant Chatbot

A customer support chatbot for a small clothing shop. It answers in English, Bangla or Banglish.

**Live demo:** https://adil-shop-bot.streamlit.app

## Features
- Answers questions about price, size, stock and delivery charge
- Remembers the conversation for follow-up questions
- Calculates bills with discount using Python code, not AI guesswork
- Checks stock when calculating a bill
- Shows the shop phone number if the service fails

## Tech Stack
| Tool | Why it is used |
|---|---|
| Python | Main application logic |
| Gemini API | Understands questions and writes replies |
| Function calling | Lets the AI use Python for exact calculation |
| Streamlit | Web chat interface and hosting |
| JSON | Product data that can be edited without touching code |

## Run Locally
1. `pip install -r requirements.txt`
2. Set the `GEMINI_API_KEY` environment variable
3. `streamlit run app.py`

## Note
This is a practice project. The shop, products and phone number are examples.
