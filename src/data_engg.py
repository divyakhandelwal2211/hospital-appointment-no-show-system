import pandas as pd
from dataset.load_data import load_appointment_data


def feature_engineering():
    """
    Loads raw appointment data from MySQL
    Performs only feature engineering (no encoding)
    Returns updated dataframe
    """

    print("📌 Loading data from MySQL...")
    df = load_appointment_data()

    print("✅ Data Loaded Successfully!")
    print("Shape:", df.shape)

    # -------------------------------
    # Drop useless ID columns
    # -------------------------------
    print("📌 Dropping ID columns...")

    df.drop(["PatientId", "AppointmentID"], axis=1, inplace=True)

    # -------------------------------
    # Convert Date Columns
    # -------------------------------
    print("📌 Converting ScheduledDay and AppointmentDay to datetime...")

    df["ScheduledDay"] = pd.to_datetime(df["ScheduledDay"])
    df["AppointmentDay"] = pd.to_datetime(df["AppointmentDay"])

    # -------------------------------
    # Feature Engineering: WaitingDays
    # -------------------------------
    print("📌 Creating WaitingDays feature...")

    df["WaitingDays"] = (df["AppointmentDay"] - df["ScheduledDay"]).dt.days

    # -------------------------------
    # Drop original date columns
    # -------------------------------
    print("📌 Dropping date columns...")

    df.drop(["ScheduledDay", "AppointmentDay"], axis=1, inplace=True)

    print("✅ Feature Engineering Completed!")
    print("Final Shape:", df.shape)

    return df


# -------------------------------
# Run for Testing
# -------------------------------
if __name__ == "__main__":
    df_engg = feature_engineering()

    print("\n📌 Data Preview After Feature Engineering:")
    print(df_engg.head())

    df_engg.to_csv("feature_engineered_data.csv", index=False)
    print("\n✅ Feature engineered dataset saved successfully!")
