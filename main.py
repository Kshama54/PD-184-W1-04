import pandas as pd
from pathlib import Path

def main():
    file_path = Path("datasets/clinic_appointments.csv")

    if not file_path.exists():
        print("Dataset not found!")
        return

    df = pd.read_csv(file_path)

    print("\nDATASET VALIDATION")
    print("------------------")

    required_columns = [
        "appointment_id",
        "clinic_id",
        "patient_id",
        "appointment_datetime",
        "status"
    ]

    missing = [col for col in required_columns if col not in df.columns]

    if missing:
        print("Missing required columns:", missing)
        print("Please check the dataset format.")
        return

    df["appointment_datetime"] = pd.to_datetime(
        df["appointment_datetime"], errors="coerce"
    )

    active = df[
        df["status"].str.lower().eq("booked")
    ].copy()

    conflicts = active[
        active.duplicated(
            subset=["clinic_id", "appointment_datetime"],
            keep=False
        )
    ].sort_values(["clinic_id", "appointment_datetime"])

    print("Total appointments:", len(df))
    print("Total conflicts:", len(conflicts))

    if conflicts.empty:
        print("No appointment conflicts found.")
    else:
        print("\nCONFLICT DETAILS:")
        print(conflicts.to_string(index=False))

if __name__ == "__main__":
    main()