class Vehicle:
    def __init__(self, plate):
        self._plate = plate        
        self._entry_time = None

    def get_plate(self):
        return self._plate

    def get_entry_time(self):
        return self._entry_time

    def set_entry_time(self, time):
        self._entry_time = time

    def vehicle_type(self):
        return "vehicle"


class Car(Vehicle):                  
    def vehicle_type(self):
        return "car"


class Bike(Vehicle):
    def vehicle_type(self):
        return "bike"


class Truck(Vehicle):
    def vehicle_type(self):
        return "truck"


class ParkingSlot:
    def __init__(self, slot_id, slot_type="car"):
        self.slot_id = slot_id
        self.slot_type = slot_type
        self.vehicle = None

    def is_free(self):
        return self.vehicle is None