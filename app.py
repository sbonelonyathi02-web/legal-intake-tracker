from datetime import date
import streamlit as st

st.title("Legal request intake")

with st.form("intake"):
    title = st.text_input("Request title *")
    name = st.text_input("Requester name *")
    email = st.text_input("Requester email *")
    other_party = st.text_input("Other party's name *")
    nda_type = st.selectbox("NDA type *", ["Mutual", "One-way"], index=None)
    purpose = st.text_area("Purpose *")
    template = st.selectbox("Whose template? *", ["Ours", "Theirs"], index=None)
    needed = st.date_input("Date needed *", value=None, min_value=date.today())
    document = st.file_uploader("NDA document", type=["pdf", "docx"])
    notes = st.text_area("Notes")
    submitted = st.form_submit_button("Submit")

if submitted:
    required = [title, name, email, other_party, purpose]
    if all(x.strip() for x in required) and nda_type and template and needed:
        st.success(f"Received: {title}")
    else:
        st.error("Please fill in all fields marked with *.")