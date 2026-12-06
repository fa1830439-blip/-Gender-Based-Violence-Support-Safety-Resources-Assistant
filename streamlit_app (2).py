import os
import streamlit as st
from dotenv import load_dotenv
from src.agents import get_support_response

load_dotenv()

st.set_page_config(
    page_title="GBV Support & Safety Resources Assistant",
    page_icon="💜",
    layout="centered"
)

st.title("GBV Support & Safety Resources Assistant")
st.caption(
    "This assistant provides general information only. It does not investigate cases, "
    "assess danger, identify anyone, or replace professional help."
)

st.error(
    "**If you are in immediate danger, contact local emergency services now.** "
    "If it is safe, consider moving to a safer location and contacting a trusted person."
)

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello. I can share general information about support options, safety "
                "planning, reporting, counseling, medical care, legal aid, and shelter.\n\n"
                "You do not need to share personal details. What would you like to know?"
            )
        }
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_message = st.chat_input("Ask a general question about support or safety information")

if user_message:
    st.session_state.messages.append({"role": "user", "content": user_message})
    with st.chat_message("user"):
        st.markdown(user_message)

    with st.chat_message("assistant"):
        with st.spinner("Finding supportive information..."):
            response = get_support_response(user_message)
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})

st.sidebar.title("Support Categories")
st.sidebar.info(
    "- Emergency help\n"
    "- Medical support\n"
    "- Counseling\n"
    "- Legal aid\n"
    "- Shelter / safe space\n"
    "- Reporting information\n"
    "- Child protection"
)

st.sidebar.warning(
    "This assistant does **not** store a permanent case record. Avoid sharing "
    "names, addresses, phone numbers, ID numbers, or exact locations."
)

st.sidebar.caption(
    "This project is for educational and demonstration purposes. Replace sample "
    "resource contacts with verified local services before real-world use."
)
