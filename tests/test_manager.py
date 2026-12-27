import pytest
from parking.manager import ParkingLot, ParkingFullError, DuplicateVehicleError, VehicleNotFoundError
from parking.manager import ParkingLot, ParkingFullError, DuplicateVehicleError


def test_check_in_gives_first_slot():
    lot = ParkingLot()
    slot = lot.check_in("LEA-1234", "car")
    assert slot.slot_id == 1
    assert len(lot.available_slots()) == 19


def test_duplicate_plate_blocked():
    lot = ParkingLot()
    lot.check_in("LEA-1234", "car")
    with pytest.raises(DuplicateVehicleError):
        lot.check_in("LEA-1234", "car")


def test_lot_full():
    lot = ParkingLot()
    for i in range(5):
        lot.check_in("TRK-" + str(i), "truck")
    with pytest.raises(ParkingFullError):
        lot.check_in("TRK-99", "truck")
def test_check_out_frees_slot():
    lot = ParkingLot()
    lot.check_in("LEA-1234", "car")
    vehicle, hours = lot.check_out("LEA-1234")
    assert vehicle.get_plate() == "LEA-1234"
    assert len(lot.available_slots()) == 20


def test_check_out_unknown_plate():
    lot = ParkingLot()
    with pytest.raises(VehicleNotFoundError):
        lot.check_out("XXX-000")