
import streamlit as st

st.set_page_config(
    page_title="Hospital Bill Calculator",
    page_icon="🏥",
    layout="centered"
)

st.title("🏥 Hospital Bill Calculator")
st.write("Welcome to Hospital Billing System")

st.divider()

st.subheader("Patient Details")

patient_name = st.text_input("Patient Name")
age = st.number_input("Patient Age", min_value=0, max_value=120, step=1)
patient_id = st.text_input("Patient ID")

st.divider()

st.subheader("Hospital Charges")

room_charge = st.number_input("Room Charge (₹)", min_value=0.0)
doctor_charge = st.number_input("Doctor Consultation (₹)", min_value=0.0)
medicine_charge = st.number_input("Medicine Charge (₹)", min_value=0.0)
test_charge = st.number_input("Lab Test Charge (₹)", min_value=0.0)
operation_charge = st.number_input("Operation Charge (₹)", min_value=0.0)

discount = st.number_input(
    "Discount (%)",
    min_value=0.0,
    max_value=100.0
)

if st.button("Generate Hospital Bill"):

    if not patient_name:
        st.error("Please enter patient name.")

    else:
        total = (
            room_charge +
            doctor_charge +
            medicine_charge +
            test_charge +
            operation_charge
        )

        discount_amount = total * discount / 100
        final_amount = total - discount_amount

        st.divider()
        st.success("Hospital Bill Generated Successfully!")

        st.subheader("Patient Bill Summary")

        st.write("Patient Name:", patient_name)
        st.write("Patient Age:", age)
        st.write("Patient ID:", patient_id)

        st.write("Room Charge: ₹", room_charge)
        st.write("Doctor Charge: ₹", doctor_charge)
        st.write("Medicine Charge: ₹", medicine_charge)
        st.write("Lab Test Charge: ₹", test_charge)
        st.write("Operation Charge: ₹", operation_charge)

        st.write("Total Amount: ₹", total)
        st.write("Discount Amount: ₹", discount_amount)

        st.subheader(f"Final Payable Amount: ₹{final_amount:,.2f}")
