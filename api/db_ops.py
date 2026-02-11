from dataset.df_config import get_connection


def save_prediction_log(user_data, probability, risk_level, action):
    """
    Save user input + prediction results into MySQL logs table
    """

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO prediction_logs
    (Gender, Age, Neighbourhood, Scholarship, Hipertension,
     Diabetes, Alcoholism, Handcap, SMS_received, WaitingDays,
     no_show_probability, risk_level, recommended_action)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        user_data["Gender"],
        user_data["Age"],
        user_data["Neighbourhood"],
        user_data["Scholarship"],
        user_data["Hipertension"],
        user_data["Diabetes"],
        user_data["Alcoholism"],
        user_data["Handcap"],
        user_data["SMS_received"],
        user_data["WaitingDays"],
        probability,
        risk_level,
        action
    )

    cursor.execute(query, values)

    conn.commit()
    cursor.close()
    conn.close()
