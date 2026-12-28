# Appointment Slot Conflict Validation

## Project Overview

This project detects appointment slot conflicts
within the same clinic using Python and Pandas.

## Dataset

File: data/appointment_intake_log.csv

The dataset contains:
- appointment_id
- clinic_id
- patient_id
- appointment_datetime
- status

The sample dataset contains 33 records across
3 clinics, including deliberate slot conflicts.

## Installation

Install dependencies:

pip install -r requirements.txt

## Run the Project

python scripts/validate_slot_conflicts.py

## Conflict Detection Logic

The script checks appointments using:

- clinic_id
- appointment_datetime

If multiple appointments share the same clinic
and exact appointment date and time, they are
reported as conflicting appointments.

## Technologies Used

- Python
- Pandas
- CSV
- VS Code
-