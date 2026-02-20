import streamlit as st
import pandas as pd

st.set_page_config(page_title="Hospital Management System", layout="wide")

st.title("🏥 Hospital Management System")

menu = st.sidebar.selectbox(
    "Select Option",
    ["Home", "Register Patient", "View Patients"]
)

if "patients" not in st.session_state:
    st.session_state.patients = []

if menu == "Home":
    st.subheader("Welcome to Online Hospital Portal")
    st.write("Use this application to register and manage patient records.")

elif menu == "Register Patient":
    st.subheader("Patient Registration Form")

    name = st.text_input("Patient Name")
    age = st.number_input("Age", min_value=0, max_value=120)
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    problem = st.text_area("Medical Issue")

    if st.button("Register"):
        if name != "":
            st.session_state.patients.append({
                "Name": name,
                "Age": age,
                "Gender": gender,
                "Problem": problem
            })
            st.success("Patient Registered Successfully!")
        else:
            st.error("Please enter patient name.")

elif menu == "View Patients":
    st.subheader("Registered Patients")

    if len(st.session_state.patients) > 0:
        df = pd.DataFrame(st.session_state.patients)
        st.dataframe(df)
    else:
        st.warning("No patients registered yet.")