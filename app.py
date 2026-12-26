import streamlit as st
import pandas as pd
from datetime import date


st.set_page_config(
    page_title="Bank Loan Approval Portal",
    page_icon="🏦",
    layout="wide",
)


IPO_OFFERS = [
    {
        "company": "NovaGrid Energy",
        "symbol": "NGE",
        "sector": "Clean Energy",
        "price": 260,
        "lot_size": 40,
        "issue_size": "₹1,200 Cr",
        "open_date": "15 Dec 2026",
        "close_date": "18 Dec 2026",
        "interest": 7.5,
        "max_ltv": 80,
    },
    {
        "company": "Atlas Digital Systems",
        "symbol": "ADS",
        "sector": "Technology",
        "price": 410,
        "lot_size": 30,
        "issue_size": "₹950 Cr",
        "open_date": "16 Dec 2026",
        "close_date": "19 Dec 2026",
        "interest": 8.0,
        "max_ltv": 75,
    },
    {
        "company": "Meridian Healthcare",
        "symbol": "MHC",
        "sector": "Healthcare",
        "price": 180,
        "lot_size": 65,
        "issue_size": "₹680 Cr",
        "open_date": "17 Dec 2026",
        "close_date": "21 Dec 2026",
        "interest": 7.8,
        "max_ltv": 70,
    },
]


if "applications" not in st.session_state:
    st.session_state.applications = [
        {
            "Application ID": "IPO-1001",
            "Customer": "Rahul Sharma",
            "Email": "rahul@example.com",
            "Phone": "9876543210",
            "PAN": "ABCDE1234F",
            "City": "Mumbai",
            "DOB": "1992-05-14",
            "IPO": "NovaGrid Energy",
            "Lots": 2,
            "Requested Loan": 180000,
            "Tenure": 12,
            "Interest": 7.5,
            "Status": "Pending",
            "Submitted": "2026-12-14",
        },
        {
            "Application ID": "IPO-1002",
            "Customer": "Priya Nair",
            "Email": "priya@example.com",
            "Phone": "9988776655",
            "PAN": "PQRSX5678N",
            "City": "Bengaluru",
            "DOB": "1988-09-20",
            "IPO": "Atlas Digital Systems",
            "Lots": 1,
            "Requested Loan": 250000,
            "Tenure": 18,
            "Interest": 8.0,
            "Status": "Pending",
            "Submitted": "2026-12-14",
        },
        {
            "Application ID": "IPO-1003",
            "Customer": "Amit Verma",
            "Email": "amit@example.com",
            "Phone": "9123456780",
            "PAN": "LMNOP9012Q",
            "City": "Pune",
            "DOB": "1995-02-10",
            "IPO": "Meridian Healthcare",
            "Lots": 3,
            "Requested Loan": 120000,
            "Tenure": 9,
            "Interest": 7.8,
            "Status": "Approved",
            "Submitted": "2026-12-13",
        },
    ]


def format_currency(value):
    return f"₹{value:,.0f}"


def calculate_emi(principal, annual_rate, months):
    monthly_rate = annual_rate / 12 / 100
    if monthly_rate == 0:
        return principal / months
    return principal * monthly_rate * (1 + monthly_rate) ** months / ((1 + monthly_rate) ** months - 1)


def add_application(application):
    st.session_state.applications.append(application)


st.title("Bank Loan Approval Portal")
st.caption("Review IPO loan applications and make bank decisions")

st.warning(
    "Prototype only. This app does not provide financial advice or process real loans.",
    icon="⚠️",
)

page = st.sidebar.radio(
    "Menu",
    ["Bank Approval", "IPO Offers", "Loan Eligibility", "Apply for Loan"],
)

if page == "IPO Offers":
    st.header("Active IPO Offers")
    st.write("Explore IPO opportunities and compare loan terms.")

    for offer in IPO_OFFERS:
        with st.container(border=True):
            col1, col2, col3 = st.columns([2, 2, 1])
            with col1:
                st.subheader(offer["company"])
                st.caption(f"{offer['symbol']} · {offer['sector']}")
                st.write(f"Issue size: **{offer['issue_size']}**")
            with col2:
                st.metric("Price band", format_currency(offer["price"]))
                st.write(f"Lot size: **{offer['lot_size']} shares**")
            with col3:
                st.metric("Loan rate", f"{offer['interest']}%")
                st.write(f"Max LTV: **{offer['max_ltv']}%**")
                st.write(f"{offer['open_date']} - {offer['close_date']}")

elif page == "Loan Eligibility":
    st.header("Loan Eligibility Calculator")

    col1, col2 = st.columns(2)
    with col1:
        selected_company = st.selectbox(
            "Select IPO",
            [offer["company"] for offer in IPO_OFFERS],
        )
        selected_offer = next(o for o in IPO_OFFERS if o["company"] == selected_company)
        lots = st.number_input("Number of lots", min_value=1, max_value=100, value=2)
        annual_income = st.number_input("Annual income (₹)", min_value=0, value=900000, step=50000)
        existing_emi = st.number_input("Existing monthly EMI (₹)", min_value=0, value=12000, step=1000)

    with col2:
        investment = selected_offer["price"] * selected_offer["lot_size"] * lots
        max_loan = investment * selected_offer["max_ltv"] / 100
        estimated_eligible = min(max_loan, annual_income * 0.35 - existing_emi * 12)
        eligible_loan = max(0, estimated_eligible)
        tenure = st.slider("Loan tenure (months)", 3, 24, 12)
        emi = calculate_emi(eligible_loan, selected_offer["interest"], tenure)

        st.metric("Investment required", format_currency(investment))
        st.metric("Estimated eligible loan", format_currency(eligible_loan))
        st.metric("Estimated monthly EMI", format_currency(emi))

        if eligible_loan <= 0:
            st.error("The current income and EMI profile does not qualify for this loan.")
        else:
            st.success("You may be eligible. Submit an application for bank review.")

elif page == "Apply for Loan":
    st.header("IPO Loan Application")

    with st.form("loan_application"):
        st.subheader("Customer details")
        col1, col2 = st.columns(2)
        with col1:
            customer_name = st.text_input("Full name")
            phone = st.text_input("Mobile number")
            city = st.text_input("City")
        with col2:
            email = st.text_input("Email address")
            pan = st.text_input("PAN number")
            dob = st.date_input("Date of birth", min_value=date(1950, 1, 1), max_value=date.today())

        st.subheader("Loan details")
        col3, col4 = st.columns(2)
        with col3:
            selected_company = st.selectbox(
                "IPO",
                [offer["company"] for offer in IPO_OFFERS],
            )
            selected_offer = next(o for o in IPO_OFFERS if o["company"] == selected_company)
            lots = st.number_input("Lots", min_value=1, max_value=100, value=1)
        with col4:
            requested_amount = st.number_input(
                "Requested loan amount (₹)",
                min_value=10000,
                max_value=5000000,
                value=100000,
                step=10000,
            )
            tenure = st.selectbox("Tenure", [3, 6, 9, 12, 18, 24])

        consent = st.checkbox("I confirm that the information provided is accurate.")
        submitted = st.form_submit_button("Submit application", type="primary")

        if submitted:
            if not customer_name or not phone or not email or not pan or not consent:
                st.error("Please complete all required details and provide consent.")
            else:
                application = {
                    "Application ID": f"IPO-{len(st.session_state.applications) + 1001}",
                    "Customer": customer_name,
                    "Email": email,
                    "Phone": phone,
                    "PAN": pan,
                    "City": city,
                    "DOB": dob.isoformat(),
                    "IPO": selected_company,
                    "Lots": lots,
                    "Requested Loan": requested_amount,
                    "Tenure": tenure,
                    "Interest": selected_offer["interest"],
                    "Status": "Pending",
                    "Submitted": date.today().isoformat(),
                }
                add_application(application)
                st.success(
                    f"Application {application['Application ID']} submitted successfully."
                )

elif page == "Bank Approval":
    st.header("Loan Approval Dashboard")
    st.write("Review customer applications and approve or reject IPO loans.")

    applications = pd.DataFrame(st.session_state.applications)
    pending_count = (applications["Status"] == "Pending").sum()
    approved_count = (applications["Status"] == "Approved").sum()
    rejected_count = (applications["Status"] == "Rejected").sum()
    total_requested = applications["Requested Loan"].sum()

    metric1, metric2, metric3, metric4 = st.columns(4)
    metric1.metric("Applications", len(applications))
    metric2.metric("Pending review", pending_count)
    metric3.metric("Approved", approved_count)
    metric4.metric("Requested amount", format_currency(total_requested))

    st.subheader("Application queue")
    status_filter = st.pills(
        "Filter by status",
        ["All", "Pending", "Approved", "Rejected"],
        default="All",
    )
    filtered = applications
    if status_filter != "All":
        filtered = applications[applications["Status"] == status_filter]

    queue_columns = [
        "Application ID",
        "Customer",
        "IPO",
        "Requested Loan",
        "Tenure",
        "Status",
        "Submitted",
    ]
    st.dataframe(
        filtered[queue_columns],
        use_container_width=True,
        hide_index=True,
    )

    if filtered.empty:
        st.info("No applications match this status.")
    else:
        st.subheader("Review application")
        selected_id = st.selectbox("Application", filtered["Application ID"].tolist())
        selected = next(
            app for app in st.session_state.applications
            if app["Application ID"] == selected_id
        )

        customer_col, loan_col = st.columns(2)
        with customer_col:
            with st.container(border=True):
                st.write("**Customer information**")
                st.write(f"Name: **{selected['Customer']}**")
                st.write(f"City: **{selected['City']}**")
                st.write(f"Phone: **{selected['Phone']}**")
                st.write(f"Email: **{selected['Email']}**")
                st.write(f"PAN: **{selected['PAN']}**")
        with loan_col:
            with st.container(border=True):
                st.write("**Loan information**")
                st.write(f"IPO: **{selected['IPO']}**")
                st.write(f"Requested amount: **{format_currency(selected['Requested Loan'])}**")
                st.write(f"Tenure: **{selected['Tenure']} months**")
                st.write(f"Interest: **{selected['Interest']}%**")
                st.write(f"Current status: **{selected['Status']}**")

        action = st.radio(
            "Bank decision",
            ["Approve", "Reject"],
            horizontal=True,
        )
        note = st.text_area("Approval or rejection note", placeholder="Enter officer comments")

        if st.button("Submit bank decision", type="primary"):
            selected["Status"] = "Approved" if action == "Approve" else "Rejected"
            selected["Decision Note"] = note
            selected["Decision Date"] = date.today().isoformat()
            st.success(f"Application {selected_id} has been {selected['Status'].lower()}.")
            st.rerun()
