# Legal Intake Tracker (work in progress)

A prototype for submitting and tracking NDA review requests. All data is invented.

## What it does
- Takes requests through a form with required fields
- Tracks status and reviewer
- Flags overdue requests
- Feeds a Power BI dashboard from a CSV export

## Dashboard
![Dashboard](Dashboard.png)

## Process before and after. The map shows the target process. Recording expiry dates and highlighting unassigned requests are still planned.
![Process map](nda_review_before_and_after.svg)

## Run it
    py -m pip install streamlit pandas
    py -m streamlit run app.py
