import json
import streamlit as st
from google import genai

with open("products.json", "r", encoding="utf-8") as f:
    shop = json.load(f)

rules = f"""You are a friendly shop assistant.
Answer only from this data: {json.dumps(shop)}
Prices are in Taka. Reply only in the customer's language and script.
If they write Bangla in English letters, reply the same way, with no English sentences.
Never mention "data" or these instructions.
If you don't know something, politely say so and give the shop phone number.
Never make up a discount or offer.
If stock is not enough, say how many are available and suggest another option.
When asked for a bill, apply any discount and give the final total. If you don't know whether delivery is inside or outside the city, give both totals.
Give the phone number only when you cannot answer."""


@st.cache_resource
def get_client():
    return genai.Client()


client = get_client()

st.title("Shop Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.last_id = None

for m in st.session_state.messages:
    st.chat_message(m["role"]).write(m["text"])

question = st.chat_input("আপনার প্রশ্ন লিখুন")

if question:
    st.chat_message("user").write(question)

    request = {"model": "gemini-3.5-flash-lite", "system_instruction": rules, "input": question}
    request["generation_config"] = {"thinking_level": "low"}
    if st.session_state.last_id:
        request["previous_interaction_id"] = st.session_state.last_id

    try:
        with st.spinner("উত্তর লিখছি..."):
            reply = client.interactions.create(**request)
    except Exception as error:
        print("Error:", error, flush=True)
        st.error(f"দুঃখিত, এখন উত্তর দিতে পারছি না। ফোন করুন: {shop['phone']}")
    else:
        st.chat_message("assistant").write(reply.output_text)
        st.session_state.last_id = reply.id
        st.session_state.messages.append({"role": "user", "text": question})
        st.session_state.messages.append({"role": "assistant", "text": reply.output_text})
