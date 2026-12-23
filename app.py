import uuid
import requests
import streamlit as st

def reset():
    st.session_state.pop("payload", None)
    st.session_state.pop("reply", None)

def post(payload, test):
    path = "webhook-test" if test else "webhook"
    try:
        r = requests.post(f"http://127.0.0.1:5678/{path}/customer", json=payload, timeout=300)
        st.session_state.reply = r.json()["reply"]
    except (requests.RequestException, ValueError, KeyError):
        st.session_state.reply = "Could not reach support. Please replay the same event."

st.title("Customer support")
customer = st.selectbox("Customer", ["A", "B"], on_change=reset,
                        format_func={"A": "A (Fatima)", "B": "B (Ahmed)"}.get)
message = st.text_input("Message", max_chars=500)
test = st.checkbox("Test URL")

if st.button("Send") and message.strip():
    st.session_state.payload = {"customer": customer, "event": str(uuid.uuid4()), "message": message}
    post(st.session_state.payload, test)
if st.button("Replay same event", disabled="payload" not in st.session_state):
    post(st.session_state.payload, test)

if "reply" in st.session_state:
    st.text(st.session_state.reply)
    st.caption("Event: " + st.session_state.payload["event"])
