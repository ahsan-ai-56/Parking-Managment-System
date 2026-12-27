import math
from datetime import datetime
import streamlit as st
from parking.manager import ParkingFullError, DuplicateVehicleError, VehicleNotFoundError
from parking.storage import save_state, load_state, save_history, load_history
from parking.fee import calculate_fee, RATES


st.set_page_config(page_title="Parking Management System", page_icon="🅿️", layout="wide")
st.title("🅿️ Parking Management System")

if "lot" not in st.session_state:
    st.session_state.lot = load_state()
    st.session_state.history = load_history()
    save_history(st.session_state.history)    
    st.session_state.history = []
lot = st.session_state.lot

stats_box = st.container()          # upar jagah rakhi, numbers neeche se bharenge

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["Check-In", "Check-Out", "Slots", "History", "Search", "Report"])
# ---------------- Check-In ----------------
with tab1:
    plate_in = st.text_input("Vehicle plate number", key="plate_in")
    vtype = st.selectbox("Vehicle type", ["car", "bike", "truck"])
    if st.button("Check-In"):
        plate = plate_in.strip().upper()
        if plate == "":
            st.error("Plate number likhein")
        else:
            try:
                slot = lot.check_in(plate, vtype)
                save_state(lot)
                st.success(f"{plate} ko slot {slot.slot_id} mila")
            except (ParkingFullError, DuplicateVehicleError) as e:
                st.error(str(e))

# ---------------- Check-Out ----------------
with tab2:
    plate_out = st.text_input("Vehicle plate number", key="plate_out")
    if st.button("Check-Out"):
        plate = plate_out.strip().upper()
        try:
            vehicle, hours = lot.check_out(plate)
            billed_hours = max(1, math.ceil(hours))
            fee = calculate_fee(vehicle.vehicle_type(), hours)
            save_state(lot)
            st.session_state.history.append({
                "plate": plate,
                "type": vehicle.vehicle_type(),
                "hours": billed_hours,
                "fee": fee,
            })
            exit_time = datetime.now()
            st.success("Check-out ho gaya")
            st.markdown("### 🧾 Receipt")
            st.write(f"**Plate:** {plate}")
            st.write(f"**Type:** {vehicle.vehicle_type()}")
            st.write(f"**Entry:** {str(vehicle.get_entry_time())[:19]}")
            st.write(f"**Exit:** {str(exit_time)[:19]}")
            st.write(f"**Ghante (round up):** {billed_hours}")
            st.write(f"**Rate:** Rs {RATES[vehicle.vehicle_type()]} per ghanta")
            st.write(f"**Total Fee:** Rs {fee}")
        except VehicleNotFoundError as e:
            st.error(str(e))

# ---------------- Slots ----------------
with tab3:
    for i in range(0, len(lot.slots), 5):
        cols = st.columns(5)
        for col, slot in zip(cols, lot.slots[i:i + 5]):
            if slot.is_free():
                col.success(f"Slot {slot.slot_id} ({slot.slot_type})  \nFree")
            else:
                col.error(f"Slot {slot.slot_id} ({slot.slot_type})  \n{slot.vehicle.get_plate()}")

    st.subheader("Parked Vehicles")
    parked = []
    for s in lot.slots:
        if s.vehicle is not None:
            parked.append({"slot": s.slot_id, "plate": s.vehicle.get_plate(),
                           "type": s.vehicle.vehicle_type(),
                           "entry time": str(s.vehicle.get_entry_time())[:19]})
    if parked:
        st.table(parked)
    else:
        st.info("Abhi koi gaadi parked nahi hai")

# ---------------- History ----------------
with tab4:
    if st.session_state.history:
        st.table(st.session_state.history)
    else:
        st.info("Abhi koi check-out nahi hua")

# ---------------- Search ----------------
with tab5:
    search_plate = st.text_input("Search plate number", key="search_plate")
    if st.button("Search"):
        plate = search_plate.strip().upper()
        found = False
        for s in lot.slots:
            if s.vehicle is not None and s.vehicle.get_plate() == plate:
                st.success(f"{plate} slot {s.slot_id} me parked hai")
                st.write(f"Type: {s.vehicle.vehicle_type()}")
                st.write(f"Entry: {str(s.vehicle.get_entry_time())[:19]}")
                found = True
        if not found:
            st.warning("Ye gaadi parked nahi hai")

# ---------------- Report ----------------
with tab6:
    history = st.session_state.history
    occupied = len(lot.slots) - len(lot.available_slots())
    c1, c2, c3 = st.columns(3)
    c1.metric("Vehicles checked out", len(history))
    c2.metric("Total revenue (Rs)", sum(h["fee"] for h in history))
    c3.metric("Occupancy %", round(occupied / len(lot.slots) * 100))

    revenue_by_type = {}
    for h in history:
        revenue_by_type[h["type"]] = revenue_by_type.get(h["type"], 0) + h["fee"]
    if revenue_by_type:
        st.subheader("Revenue by vehicle type")
        st.bar_chart(revenue_by_type)
    else:
        st.info("Abhi koi check-out nahi hua")

# ---------------- Top stats (sab se aakhir me bharte hain) ----------------
total = len(lot.slots)
free = len(lot.available_slots())
revenue = sum(h["fee"] for h in st.session_state.history)
with stats_box:
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Slots", total)
    c2.metric("Free", free)
    c3.metric("Occupied", total - free)
    c4.metric("Revenue (Rs)", revenue)