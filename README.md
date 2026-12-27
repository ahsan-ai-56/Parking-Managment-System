# Parking Management System

A Python application that automates vehicle entry, exit, slot allocation and parking fee calculation. Built with OOP, file handling (JSON) and Streamlit.

## Problem
Manual parking management causes traffic congestion, makes it hard to track free slots, and leads to mistakes in fee calculation.

## Solution
The system digitally handles vehicle check-in and check-out, allocates slots automatically and calculates the fee, which saves time and reduces human errors.

## Features
- Vehicle check-in and check-out by plate number
- Automatic slot allocation (10 car, 5 bike and 5 truck slots)
- Duplicate plate and lot-full handling with custom errors
- Fee calculation per vehicle type (minimum 1 hour, rounded up)
- Slot grid showing free and occupied slots
- Payment history and revenue summary
- Data saved in JSON files, so it is not lost when the app is closed
- Receipt on check-out (plate, entry and exit time, hours, rate, total fee)
- Payment history saved in payments.json

## Fee rates (per hour)
| Vehicle | Rate (Rs) |
|---|---|
| Bike | 20 |
| Car | 50 |
| Truck | 100 |

## Technologies
- Python 3
- Streamlit (frontend)
- JSON (file handling)
- pytest (testing)

## How to run
```
pip install streamlit pytest
python -m streamlit run app.py
```
Run the tests:
```
python -m pytest
```

## Project structure
| File | Purpose |
|---|---|
| `app.py` | Streamlit frontend (Check-In, Check-Out, Slots, History tabs) |
| `parking/models.py` | Vehicle, Car, Bike, Truck and ParkingSlot classes |
| `parking/manager.py` | ParkingLot: check_in, check_out and custom errors |
| `parking/fee.py` | Fee calculation |
| `parking/storage.py` | Saving and loading data from JSON files |
| `tests/` | pytest tests |

## OOP concepts used
- **Classes and objects:** Vehicle, ParkingSlot, ParkingLot
- **Inheritance:** Car, Bike and Truck inherit from Vehicle
- **Polymorphism:** each vehicle class returns its own `vehicle_type()`
- **Exception handling:** ParkingFullError, DuplicateVehicleError, VehicleNotFoundError
- **Encapsulation:** plate and entry time are private (`_plate`, `_entry_time`) and accessed through getter and setter methods

## Testing
Tests are written with pytest and cover check-in, check-out, duplicate plates, a full lot, fee calculation, and saving and loading data.

## Future work
- Receipt on check-out
- Search vehicle by plate number
- Daily revenue and occupancy report
- Search vehicle by plate number
- Report with total revenue, occupancy and revenue by vehicle type

## Team
- Muhammad Ahsan: parking logic, fee calculation, frontend
- Muhammad Mujahid: README, storage tests