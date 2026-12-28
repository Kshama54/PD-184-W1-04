import pandas as pd
from pathlib import Path

# Locate project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset path
DATA_FILE = BASE_DIR / "data" / "appointment_intake_log.csv"

# Required columns
REQUIRED_COLUMNS = [
    "appointment_id",
    "clinic_id",
    "patient_id",
    "appointment_datetime",
    "status"
]


def validate_slot_conflicts():

    # Check whether dataset exists
    if not DATA_FILE.exists():
        print("Error: Dataset file not found!")
        return

    # Read CSV file
    df = pd.read_csv(DATA_FILE)

    # Validate required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS if col not in df.columns
    ]

    if missing_columns:
        print("Missing columns:", missing_columns)
        return

    # Check empty values
    if df[REQUIRED_COLUMNS].isnull().any().any():
        print("Warning: Missing values found in dataset.")

    # Convert appointment datetime
    df["appointment_datetime"] = pd.to_datetime(
        df["appointment_datetime"], errors="coerce"
    )

    if df["appointment_datetime"].isnull().any():
        print("Warning: Invalid appointment dates found.")

    # Identify duplicate appointment slots
    conflicts = df[
        df.duplicated(
            subset=["clinic_id", "appointment_datetime"],
            keep=False
        )
    ].sort_values(
        by=["clinic_id", "appointment_datetime"]
    )

    print("\n========== APPOINTMENT SLOT VALIDATION ==========")

    if conflicts.empty:
        print("No appointment slot conflicts found.")

    else:
        print("Appointment slot conflicts detected:\n")

        for (clinic, date_time), group in conflicts.groupby(
            ["clinic_id", "appointment_datetime"]
        ):
            appointment_ids = group["appointment_id"].tolist()

            print(f"Clinic ID: {clinic}")
            print(f"Appointment Date & Time: {date_time}")
            print(f"Conflicting Appointment IDs: {appointment_ids}")
            print("-" * 50)

    print("\nTotal records:", len(df))
    print("Total conflicting records:", len(conflicts))


if __name__ == "__main__":
    validate_slot_conflicts()