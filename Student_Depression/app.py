import streamlit as st
import pandas as pd
import numpy as np
import json
import pickle

 


model = pickle.load(open('Student_Depression/Depression_model.pkl', 'rb'))


# Exact columns used during training
columns = [
    "Age",
    "Academic Pressure",
    "Study Satisfaction",
    "Study Hours",
    "Financial Stress",
    "Gender_Female",
    "Gender_Male",
    "Sleep Duration_5-6 hours",
    "Sleep Duration_7-8 hours",
    "Sleep Duration_Less than 5 hours",
    "Sleep Duration_More than 8 hours",
    "Dietary Habits_Healthy",
    "Dietary Habits_Moderate",
    "Dietary Habits_Unhealthy",
    "Have you ever had suicidal thoughts ?_NO",
    "Have you ever had suicidal thoughts ?_YES",
    "Family History of Mental Illness_No",
    "Family History of Mental Illness_Yes"
]


# Create a dictionary showing the position of every column
column_positions = {
    column: i
    for i, column in enumerate(columns)
}


def predict_decision(
    Gender,
    Age,
    Academic_Pressure,
    Study_Satisfaction,
    Sleep_Duration,
    Dietary_Habits,
    Suicidal_Thoughts,
    Study_Hours,
    Financial_Stress,
    Family_History_of_Mental_Illness
):

    # Create an array containing 18 zeros
    X = np.zeros(len(columns))

    
    # -----------------------------
    # NUMERICAL FEATURES
    # -----------------------------

    X[column_positions["Age"]] = Age

    X[column_positions["Academic Pressure"]] = Academic_Pressure

    X[column_positions["Study Satisfaction"]] = Study_Satisfaction

    X[column_positions["Study Hours"]] = Study_Hours

    X[column_positions["Financial Stress"]] = Financial_Stress


    # -----------------------------
    # GENDER
    # -----------------------------

    gender_column = f"Gender_{Gender}"

    if gender_column in column_positions:
        X[column_positions[gender_column]] = 1


    # -----------------------------
    # SLEEP DURATION
    # -----------------------------

    sleep_column = f"Sleep Duration_{Sleep_Duration}"

    if sleep_column in column_positions:
        X[column_positions[sleep_column]] = 1


    # -----------------------------
    # DIETARY HABITS
    # -----------------------------

    dietary_column = f"Dietary Habits_{Dietary_Habits}"

    if dietary_column in column_positions:
        X[column_positions[dietary_column]] = 1


    # -----------------------------
    # SUICIDAL THOUGHTS
    # -----------------------------

    suicidal_column = (
        f"Have you ever had suicidal thoughts ?_{Suicidal_Thoughts}"
    )

    if suicidal_column in column_positions:
        X[column_positions[suicidal_column]] = 1


    # -----------------------------
    # FAMILY HISTORY
    # -----------------------------

    family_column = (
        f"Family History of Mental Illness_{Family_History_of_Mental_Illness}"
    )

    if family_column in column_positions:
        X[column_positions[family_column]] = 1


    # Convert from:
    # (18,)
    #
    # to:
    # (1, 18)

    X = X.reshape(1, -1)


    # Make prediction
    prediction = model.predict(X)

    return prediction


    #################################################################

#STREAMLIT INTERFACE


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Student Mental Health Prediction System",
    page_icon="🧠",
    layout="centered"
)


# --------------------------------
# TITLE
# --------------------------------

st.title("Student Mental Health Prediction System")

st.write(
    "Enter the student's information below and click Predict."
)

st.divider()


# --------------------------------
# USER INPUT
# --------------------------------

Gender = st.selectbox(
    "Gender",
    ["Female", "Male"]
)


Age = st.number_input(
    "Age",
    min_value=1,
    max_value=100,
    value=20,
    step=1
)


Academic_Pressure = st.slider(
    "Academic Pressure",
    min_value=0,
    max_value=5,
    value=3
)


Study_Satisfaction = st.slider(
    "Study Satisfaction",
    min_value=0,
    max_value=5,
    value=3
)


Study_Hours = st.number_input(
    "Study Hours Per Day",
    min_value=0.0,
    max_value=24.0,
    value=5.0,
    step=0.5
)


Financial_Stress = st.slider(
    "Financial Stress",
    min_value=0,
    max_value=5,
    value=3
)


Sleep_Duration = st.selectbox(
    "Sleep Duration",
    [
        "5-6 hours",
        "7-8 hours",
        "Less than 5 hours",
        "More than 8 hours"
    ]
)


Dietary_Habits = st.selectbox(
    "Dietary Habits",
    [
        "Healthy",
        "Moderate",
        "Unhealthy"
    ]
)


Suicidal_Thoughts = st.selectbox(
    "Have you ever had suicidal thoughts?",
    [
        "NO",
        "YES"
    ]
)


Family_History_of_Mental_Illness = st.selectbox(
    "Family History of Mental Illness",
    [
        "No",
        "Yes"
    ]
)


st.divider()


# --------------------------------
# PREDICT BUTTON
# --------------------------------

if st.button("Predict", type="primary", use_container_width=True):

    prediction = predict_decision(

        Gender=Gender,

        Age=Age,

        Academic_Pressure=Academic_Pressure,

        Study_Satisfaction=Study_Satisfaction,

        Sleep_Duration=Sleep_Duration,

        Dietary_Habits=Dietary_Habits,

        Suicidal_Thoughts=Suicidal_Thoughts,

        Study_Hours=Study_Hours,

        Financial_Stress=Financial_Stress,

        Family_History_of_Mental_Illness=
        Family_History_of_Mental_Illness
    )


    # Convert prediction to a normal number
    probability = float(prediction[0])


    # --------------------------------
    # DISPLAY RESULT
    # --------------------------------

    
    st.divider()

    st.header("Prediction Result")


    if probability >= 0.5:

        st.error(
            "⚠️ The results suggest you may be experiencing "
            "signs associated with depression."
        )

        st.write(
            "This result is not a medical diagnosis. The prediction "
            "is based on patterns identified by the machine learning "
            "model from the information provided."
        )


        # --------------------------------------------------
        # GET HELP
        # --------------------------------------------------

        st.subheader("💙 Get Help")

        st.write(
            "If you have been struggling with your mood, studies, "
            "relationships, sleep, or daily activities, consider "
            "talking to someone you trust or a qualified "
            "mental-health professional."
        )

        st.markdown(
            """
            ### 🇳🇬 Mental Health Support in Nigeria

            **Mentally Aware Nigeria Initiative (MANI)**

            MANI provides mental-health information and support
            services in Nigeria.

            📞 **0809 111 6264**

            📞 **0811 168 0686**

            🌐 [Visit MANI Mental Health Resource Centre](https://mentallyaware.org/resource-centre/)
            """
        )

        st.markdown(
            """
            ### 🏥 Find Professional Help

            You can use MANI's resource centre to find
            mental-health facilities and other support resources
            in Nigeria.

            👉 [Find a Mental Health Facility](https://mentallyaware.org/resource-centre/)
            """
        )

        st.warning(
            "If you are in immediate danger or believe you may "
            "hurt yourself, call **112** or go to the nearest "
            "emergency department immediately."
        )


    else:

        st.success(
            "✅ The results do not indicate strong signs "
            "associated with depression."
        )

        st.write(
            "However, this result does not rule out depression "
            "or other mental-health difficulties. If you are "
            "struggling or feel that something is not right, "
            "consider speaking with someone you trust or a "
            "qualified mental-health professional."
        )


        # --------------------------------------------------
        # MENTAL HEALTH RESOURCES
        # --------------------------------------------------

        st.subheader("💙 Mental Health Resources")

        st.write(
            "Taking care of your mental health is important "
            "regardless of the prediction."
        )

        st.markdown(
            """
            🇳🇬 **Mental Health Support in Nigeria**

            **Mentally Aware Nigeria Initiative (MANI)**

            📞 0809 111 6264  
            📞 0811 168 0686

            🌐 [Visit MANI Mental Health Resource Centre](https://mentallyaware.org/resource-centre/)
            """
        )


    # --------------------------------------------------
    # DISCLAIMER
    # --------------------------------------------------

    st.divider()

    st.caption(
        "Disclaimer: This application is an educational machine "
        "learning project. It is not intended to diagnose, treat, "
        "or replace professional mental-health assessment."
    )
