import streamlit as st

st.title("Parking Management System")

if "parked" not in st.session_state:
    st.session_state.parked = []

st.header("Check-In")
plate = st.text_input("Vehicle plate number")
vtype = st.selectbox("Vehicle type", ["car", "bike", "truck"])

if st.button("Check-In"):
    if plate == "":
        st.error("Plate number likhein")
    else:
        st.session_state.parked.append({"plate": plate, "type": vtype})
        st.success(f"{plate} parked ho gayi")

st.header("Parked Vehicles")
st.write(f"Total: {len(st.session_state.parked)}")
st.table(st.session_state.parked)