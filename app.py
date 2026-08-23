import json
import streamlit as st

from electicitybill import ElectricityBill, BillStorage, FILE


st.set_page_config(
    page_title="Electricity Bill Calculator",
    page_icon="⚡",
    layout="wide",
)


st.markdown(
    """
    <style>
    .main-title {
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }
    .subtitle {
        color: #6b7280;
        font-size: 1.05rem;
        margin-bottom: 1.5rem;
    }
    .bill-card {
        padding: 1.5rem;
        border-radius: 14px;
        border: 1px solid rgba(128,128,128,.25);
        background: rgba(128,128,128,.06);
        margin-top: 1rem;
    }
    .total {
        font-size: 2rem;
        font-weight: 700;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def load_bills():
    try:
        with open(FILE, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


st.markdown('<div class="main-title">Electricity Bill Calculator</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Calculate, save, and review electricity bills using the original billing rules.</div>',
    unsafe_allow_html=True,
)

calculate_tab, history_tab = st.tabs(["Generate Bill", "Bill History"])

with calculate_tab:
    st.subheader("Enter Bill Details")

    with st.form("bill_form"):
        col1, col2 = st.columns(2)

        with col1:
            meter = st.text_input("Meter Number", placeholder="Enter meter number")
            units = st.number_input(
                "Units Consumed",
                min_value=0.0,
                step=1.0,
                format="%.2f",
            )

        with col2:
            month = st.text_input("Month", placeholder="e.g. August 2026")
            late_payment = st.checkbox("Late payment")

        submitted = st.form_submit_button(
            "Calculate & Save Bill",
            use_container_width=True,
            type="primary",
        )

    if submitted:
        if not meter.strip():
            st.error("Please enter a meter number.")
        elif not month.strip():
            st.error("Please enter the billing month.")
        else:
            # The original application uses Rs. 500 for a late payment.
            late_fee = 500 if late_payment else 0

            # Uses the original ElectricityBill calculation without changing it.
            bill = ElectricityBill(
                meter.strip(),
                units,
                month.strip(),
                late_fee,
            )
            data = bill.show_bill()

            # Uses the original storage method.
            BillStorage.save(data)

            st.session_state["last_bill"] = data
            st.success("Bill calculated and saved successfully.")

    if "last_bill" in st.session_state:
        data = st.session_state["last_bill"]

        st.markdown('<div class="bill-card">', unsafe_allow_html=True)
        st.subheader("Bill Summary")

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Meter Number", data["meter"])
        c2.metric("Units", f'{data["units"]:.2f}')
        c3.metric("Month", data["month"])
        c4.metric("Total Bill", f'Rs. {data["total"]:.2f}')

        st.divider()

        detail1, detail2, detail3 = st.columns(3)
        detail1.metric("Slab Charges", f'Rs. {data["slab"]:.2f}')
        detail2.metric("Fixed Charges", f'Rs. {data["fixed"]:.2f}')
        detail3.metric("Late Fee", f'Rs. {data["late_fee"]:.2f}')

        st.markdown('</div>', unsafe_allow_html=True)

with history_tab:
    st.subheader("Saved Bills")

    bills = load_bills()

    if not bills:
        st.info("No saved bills found.")
    else:
        for number, bill in enumerate(reversed(bills), start=1):
            with st.expander(
                f'Bill #{number} — Meter {bill["meter"]} — {bill["month"]}'
            ):
                c1, c2, c3, c4 = st.columns(4)
                c1.write(f'**Units:** {bill["units"]:.2f}')
                c2.write(f'**Slab:** Rs. {bill["slab"]:.2f}')
                c3.write(f'**Late Fee:** Rs. {bill["late_fee"]:.2f}')
                c4.write(f'**Total:** Rs. {bill["total"]:.2f}')

        st.download_button(
            "Download Bill History",
            data=json.dumps(bills, indent=4),
            file_name="bills.json",
            mime="application/json",
        )
