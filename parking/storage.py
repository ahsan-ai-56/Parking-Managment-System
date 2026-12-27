import json
import os
from datetime import datetime
from .manager import ParkingLot
from .models import Car, Bike, Truck

DATA_DIR = "data"
SLOTS_FILE = "data/slots.json"
VEHICLES_FILE = "data/vehicles.json"


def save_state(lot):
    os.makedirs(DATA_DIR, exist_ok=True)   

    slots_data = []
    vehicles_data = []
    for slot in lot.slots:
        plate = None
        if slot.vehicle is not None:
            plate = slot.vehicle.get_plate()
            vehicles_data.append({
                "plate": plate,
                "type": slot.vehicle.vehicle_type(),
                "slot_id": slot.slot_id,
                "entry_time": slot.vehicle.get_entry_time().isoformat()
            })
        slots_data.append({
            "slot_id": slot.slot_id,
            "slot_type": slot.slot_type,
            "plate": plate
        })

    with open(SLOTS_FILE, "w") as f:
        json.dump(slots_data, f, indent=4)
    with open(VEHICLES_FILE, "w") as f:
        json.dump(vehicles_data, f, indent=4)


def load_state():
    lot = ParkingLot()
    if not os.path.exists(VEHICLES_FILE):
        return lot                         

    try:
        with open(VEHICLES_FILE, "r") as f:
            vehicles_data = json.load(f)
    except json.JSONDecodeError:
        return lot                          

    for item in vehicles_data:
        if item["type"] == "car":
            vehicle = Car(item["plate"])
        elif item["type"] == "bike":
            vehicle = Bike(item["plate"])
        else:
            vehicle = Truck(item["plate"])
        vehicle.set_entry_time(datetime.fromisoformat(item["entry_time"]))

        for slot in lot.slots:
            if slot.slot_id == item["slot_id"]:
                slot.vehicle = vehicle
    return lot

HISTORY_FILE = "payments.json"


def save_history(history):
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f)


def load_history():
    try:
        with open(HISTORY_FILE) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []        