import random
from datetime import datetime, timedelta
from dataset.df_config import get_connection   # ✅ Import connection function


# -------------------------------
# Get MySQL Connection
# -------------------------------
conn = get_connection()
cursor = conn.cursor()

# -------------------------------
# Total rows
# -------------------------------
n_rows = 100000

# Indian neighbourhoods
neighbourhoods = [
    "Delhi", "Mumbai", "Bangalore", "Hyderabad", "Chennai",
    "Kolkata", "Jaipur", "Pune", "Ahmedabad", "Lucknow",
    "Bhopal", "Indore", "Patna", "Nagpur", "Surat"
]

data = []

# -------------------------------
# Generate Data
# -------------------------------
for i in range(n_rows):

    patient_id = random.randint(100000000, 999999999)
    appointment_id = i + 1

    gender = random.choice(["M", "F"])
    age = random.randint(1, 90)

    scheduled = datetime.now() - timedelta(days=random.randint(1, 30))
    appointment = scheduled + timedelta(days=random.randint(0, 15))

    neighbourhood = random.choice(neighbourhoods)

    scholarship = random.choice([0, 1])
    hipertension = random.choice([0, 1])
    diabetes = random.choice([0, 1])
    alcoholism = random.choice([0, 1])
    handcap = random.choice([0, 1, 2])

    sms_received = random.choice([0, 1])

    # no_show = random.choice(["Yes", "No"])
   

    # -------------------------------
    # Target Logic (Realistic No-show)
    # -------------------------------
    risk = 0

    # WaitingDays ज्यादा → patient miss कर सकता है
    if (appointment - scheduled).days > 7:
        risk += 2

    # SMS नहीं मिला → no-show chance बढ़ेगा
    if sms_received == 0:
        risk += 1

    # Alcoholism → irregular behavior
    if alcoholism == 1:
        risk += 1

    # Scholarship → travel/financial issue
    if scholarship == 1:
        risk += 1

    # Final Target Decision
    no_show = "Yes" if risk >= 3 else "No"


    data.append((
        patient_id, appointment_id, gender, age,
        scheduled, appointment, neighbourhood,
        scholarship, hipertension, diabetes,
        alcoholism, handcap, sms_received,
        no_show
    ))

# -------------------------------
# Insert Query
# -------------------------------
query = """
INSERT INTO medical_appointments
(PatientId, AppointmentID, Gender, Age,
 ScheduledDay, AppointmentDay, Neighbourhood,
 Scholarship, Hipertension, Diabetes,
 Alcoholism, Handcap, SMS_received, No_show)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

# -------------------------------
# Bulk Insert
# -------------------------------
cursor.executemany(query, data)
conn.commit()

print("✅ 100,000 Rows Inserted Successfully into MySQL Table!")

# -------------------------------
# Close Connection
# -------------------------------
cursor.close()
conn.close()

