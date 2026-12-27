from parking import storage
from parking.manager import ParkingLot


def test_save_and_load(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "DATA_DIR", str(tmp_path))
    monkeypatch.setattr(storage, "SLOTS_FILE", str(tmp_path / "slots.json"))
    monkeypatch.setattr(storage, "VEHICLES_FILE", str(tmp_path / "vehicles.json"))
    lot = ParkingLot()
    lot.check_in("LEA-1234", "car")
    storage.save_state(lot)
    lot2 = storage.load_state()
    assert lot2.is_parked("LEA-1234")


def test_load_without_file(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "VEHICLES_FILE", str(tmp_path / "none.json"))
    lot = storage.load_state()
    assert len(lot.available_slots()) == 20