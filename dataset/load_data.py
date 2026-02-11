import pandas as pd
from dataset.df_config import get_connection

def load_appointment_data():

    conn = get_connection()

    query = "SELECT * FROM medical_appointments"

    df = pd.read_sql(query, conn)

    conn.close()
    return df

if __name__ == "__main__":
    load_appointment_data()
    print("data loaded")