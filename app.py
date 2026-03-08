import streamlit as st

st.title("AI Financial Advisor")

st.write("Enter your financial details")

income = st.number_input("Monthly Income (₹)")
expenses = st.number_input("Monthly Expenses (₹)")
savings = st.number_input("Current Savings (₹)")
debt = st.number_input("Total Debt (₹)")

if st.button("Generate Financial Advice"):

    savings_rate = ((income - expenses) / income) * 100 if income != 0 else 0
    debt_ratio = (debt / income) * 100 if income != 0 else 0

    st.subheader("Financial Analysis")

    st.write(f"Savings Rate: {savings_rate:.2f}%")
    st.write(f"Debt to Income Ratio: {debt_ratio:.2f}%")

    if savings_rate < 20:
        st.warning("Try to save at least 20% of your income.")
    else:
        st.success("Good savings habit!")

    if debt_ratio > 40:
        st.error("High debt level. Focus on debt repayment.")
    else:
        st.success("Debt level looks manageable.")

    st.subheader("AI Recommendation")

    st.write(
        "Based on your financial profile, consider building an emergency fund "
        "and investing through SIPs for long-term growth."
    )