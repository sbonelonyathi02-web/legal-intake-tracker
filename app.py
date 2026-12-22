from datetime import date
import sqlite3
import pandas as pd
import streamlit as st

db = sqlite3.connect("requests.db")
db.execute("""CREATE TABLE IF NOT EXISTS requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    submitted TEXT, title TEXT, name TEXT, email TEXT,
    other_party TEXT, nda_type TEXT, purpose TEXT, template TEXT,
    needed TEXT, document TEXT, notes TEXT,
    status TEXT, reviewer TEXT)""")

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
        cur = db.execute(
            """INSERT INTO requests (submitted, title, name, email, other_party,
            nda_type, purpose, template, needed, document, notes, status, reviewer)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (str(date.today()), title, name, email, other_party, nda_type,
             purpose, template, str(needed),
             document.name if document else "", notes, "New", ""))
        db.commit()
        st.success(f"Received: {title} (request #{cur.lastrowid})")
    else:
        st.error("Please fill in all fields marked with *.")

STATUSES = ["New", "Assigned", "In review", "With other party",
            "Awaiting approval", "Awaiting signature", "Closed"]

st.subheader("Update a request")
ids = [row[0] for row in db.execute("SELECT id FROM requests")]
if ids:
    req_id = st.selectbox("Request number", ids)
    status_now, reviewer_now = db.execute(
        "SELECT status, reviewer FROM requests WHERE id = ?", (req_id,)).fetchone()
    status = st.selectbox("Status", STATUSES,
                          index=STATUSES.index(status_now), key=f"status{req_id}")
    reviewer = st.text_input("Reviewer", value=reviewer_now, key=f"reviewer{req_id}")
    if st.button("Save changes"):
        db.execute("UPDATE requests SET status = ?, reviewer = ? WHERE id = ?",
                   (status, reviewer, req_id))
        db.commit()
        st.success(f"Request #{req_id} updated")

st.subheader("All requests")
df = pd.read_sql("SELECT * FROM requests", db)
late = (pd.to_datetime(df["needed"]) < pd.Timestamp(date.today())) & (df["status"] != "Closed")
df.insert(0, "overdue", late.map({True: "Yes", False: ""}))
st.metric("Overdue requests", int(late.sum()))
st.dataframe(df, hide_index=True)
db.close()