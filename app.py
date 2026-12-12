import streamlit as st
import csv
import os
from datetime import date

st.title("My Budget Tracker - Fatma")

month = st.text_input("Which month is this? Example: December 2026")
income = st.number_input("Enter your income:", min_value=0)
rent = st.number_input("Enter rent:", min_value=0)
food = st.number_input("Enter food expenses:", min_value=0)
transport = st.number_input("Enter transport:", min_value=0)
other = st.number_input("Enter other expenses:", min_value=0)

if st.button("Save My Budget"):
    total = rent + food + transport + other
    remaining = income - total
    today = date.today()

    file_exists = os.path.isfile('my_budget.csv')
    with open('my_budget.csv', 'a', newline='') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(['Month', 'Date', 'Income', 'Rent', 'Food', 'Transport', 'Other', 'Total Expenses', 'Remaining'])
        writer.writerow([month, today, income, rent, food, transport, other, total, remaining])

    st.success(f"Saved! You have {remaining} left!")
    st.write(f"Total Expenses: {total}")

    # Chart
    st.subheader("Where Did My Money Go?")
    st.bar_chart({"Rent": rent, "Food": food, "Transport": transport, "Other": other})