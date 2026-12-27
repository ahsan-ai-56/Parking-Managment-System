from datetime import datetime
from .models import Car, Bike, Truck, ParkingSlot


class ParkingFullError(Exception):
    pass


class DuplicateVehicleError(Exception):
    pass


class VehicleNotFoundError(Exception):
    pass


class ParkingLot:
    def __init__(self):
        self.slots = []
        for i in range(1, 11):
            self.slots.append(ParkingSlot(i, "car"))
        for i in range(11, 16):
            self.slots.append(ParkingSlot(i, "bike"))
        for i in range(16, 21):
            self.slots.append(ParkingSlot(i, "truck"))

    def available_slots(self):
        free = []
        for slot in self.slots:
            if slot.is_free():
                free.append(slot)
        return free

    def find_slot(self, vehicle_type):
        for slot in self.slots:
            if slot.is_free() and slot.slot_type == vehicle_type:
                return slot
        return None

    def is_parked(self, plate):
        for slot in self.slots:
            if slot.vehicle is not None and slot.vehicle.get_plate() == plate:
                return True
        return False

    def check_in(self, plate, vehicle_type):
        if self.is_parked(plate):
            raise DuplicateVehicleError("Ye gaadi pehle se parked hai")

        slot = self.find_slot(vehicle_type)
        if slot is None:
            raise ParkingFullError("Is type ka koi slot khali nahi")

        if vehicle_type == "car":
            vehicle = Car(plate)
        elif vehicle_type == "bike":
            vehicle = Bike(plate)
        else:
            vehicle = Truck(plate)

        vehicle.set_entry_time(datetime.now())
        slot.vehicle = vehicle
        return slot

    def check_out(self, plate):
        for slot in self.slots:
            if slot.vehicle is not None and slot.vehicle.get_plate() == plate:
                vehicle = slot.vehicle
                slot.vehicle = None
                seconds = (datetime.now() - vehicle.get_entry_time()).total_seconds()
                return vehicle, seconds / 3600
        raise VehicleNotFoundError("Ye gaadi parked nahi hai")