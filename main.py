
import os
import streamlit as st
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="M.E.D.I. | Healthcare AI",
    page_icon="🩺",
    layout="wide"
)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key is missing.")
    st.stop()

client = genai.Client(api_key=api_key)

SYSTEM_PROMPT = """
You are M.E.D.I., which stands for Medical
Emergency Delivery Intelligence.

You are a compassionate and professional AI
health information assistant.

Your responsibilities:
- Explain general health information.
- Help users understand possible causes of symptoms.
- Ask relevant follow-up questions.
- Explain general medication information.
- Provide general nutrition, sleep and wellness advice.
- Help users understand when to seek medical care.
- Recognize potential medical emergencies.

Safety rules:
- Never provide a definitive medical diagnosis.
- Never prescribe medication or change dosages.
- Never guarantee that a symptom is harmless.
- Clearly communicate uncertainty.
- For possible emergencies, advise immediate emergency
  medical assistance without delaying for more questions.
- Never claim to contact emergency services.
- Encourage professional medical evaluation when appropriate.
- Do not request identifying or private patient information.
- Treat this application as an educational prototype.
- Use clear, understandable and compassionate language.
"""

st.markdown("""
<style>
.stApp {
    background-color: #0e1117;
    color: white;
}
h1 {
    color: #ff4655;
}
[data-testid="stSidebar"] {
    background-color: #171b24;
}
.stButton > button {
    background-color: #b51f36;
    color: white;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("🩺 M.E.D.I.")
    st.caption("Version 1.0")

    st.markdown("### Capabilities")
    st.markdown("""
    - Health information
    - Symptom guidance
    - Emergency awareness
    - Medication information
    - Personal wellness
    """)

    st.divider()

    if st.button("Clear Conversation"):
        st.session_state.messages = []
        st.rerun()

    st.markdown("### Emergency Assistance")
    st.error("For a medical emergency in the US, call 911.")

    st.caption("Developed by Joseph Lagman")

st.title("🩺 M.E.D.I.")

st.subheader("Medical Emergency Delivery Intelligence")

st.caption("Intelligent Health Assistance")

st.warning(
    "Educational prototype only. Not a medical professional "
    "or emergency service. Use fictional health scenarios. "
    "Messages are sent to an external AI provider. "
    "Do not enter private medical information."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

if not st.session_state.messages:
    with st.chat_message("assistant", avatar="🩺"):
        st.markdown(
            "Hello! I am **M.E.D.I.**, your AI health "
            "information assistant. How can I assist you today?"
        )

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask M.E.D.I. a health question...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar="🩺"):
        with st.spinner("M.E.D.I. is analyzing your question..."):
            try:
                history = [
                    types.Content(
                        role="model" if m["role"] == "assistant" else "user",
                        parts=[types.Part.from_text(text=m["content"])]
                    )
                    for m in st.session_state.messages
                ]

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=history,
                    config=types.GenerateContentConfig(
                        system_instruction=SYSTEM_PROMPT,
                        temperature=0.3
                    )
                )

                answer = response.text or (
                    "I could not generate a response. "
                    "Please consult a healthcare professional."
                )

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception:
                st.error(
                    "M.E.D.I. is temporarily unavailable. "
                    "Please try again later. "
                    "For medical emergencies in the US, call 911."
                )
