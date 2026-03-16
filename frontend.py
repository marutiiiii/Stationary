
import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:5000"

st.title("School Book Inventory Tester")

st.subheader("Enter Student Details")

student_name = st.text_input("Student Name")

standard = st.selectbox(
    "Select Standard",
    [1,2,3,4,5,6,7,8,9,10]
)

if st.button("Add Student & Fetch Books"):

    # -------------------------
    # ADD STUDENT
    # -------------------------

    student_data = {
        "name": student_name,
        "standard": standard
    }

    add_student = requests.post(
        f"{API_URL}/add-student",
        json=student_data
    )

    st.success("Student stored in database")

    # -------------------------
    # FETCH BOOK SET
    # -------------------------

    response = requests.get(
        f"{API_URL}/student-books/{standard}"
    )

    if response.status_code == 200:

        books = []

        for item in response.json():
            books.append({
                "Book Name": item["books"]["book_name"],
                "Qty": item["qty"],
                "Rate": item["rate"],
                "Amount": item["qty"] * item["rate"]
            })

        df = pd.DataFrame(books)

        st.subheader("Books for Student")

        st.dataframe(df)

        total = df["Amount"].sum()

        st.success(f"Total Book Set Price: ₹{total}")

    else:
        st.error("Could not fetch books")

