# Parking Management System

A Python application using OOP, file handling (JSON) and Streamlit to automate vehicle check-in, check-out, slot allocation and fee calculation.

## Problem
Manual parking causes congestion, no clear view of free slots and fee calculation mistakes.

## Features
- Vehicle check-in and check-out
- Automatic slot allocation (car, bike, truck slots)
- Duplicate plate and lot-full handling
- Automatic fee calculation
- Data saved in a JSON file
- Streamlit dashboard with slot grid and history

## How to run
```
pip install streamlit pytest
python -m streamlit run app.py
python -m pytest
```

## Project structure
- `app.py`: Streamlit frontend
- `parking/models.py`: Vehicle, Car, Bike, Truck, ParkingSlot classes
- `parking/manager.py`: ParkingLot (check_in, check_out)
- `parking/storage.py`: save and load data (JSON)
- `tests/`: pytest tests

## Team
- Ahsan
- Muhammad Mujahid
