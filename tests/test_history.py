from parking import storage


def test_history_save_and_load(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "HISTORY_FILE", str(tmp_path / "p.json"))
    storage.save_history([{"plate": "LEA-1", "fee": 50}])
    assert storage.load_history() == [{"plate": "LEA-1", "fee": 50}]


def test_history_missing_file(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "HISTORY_FILE", str(tmp_path / "none.json"))
    assert storage.load_history() == []