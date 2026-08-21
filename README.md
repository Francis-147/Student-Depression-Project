# Student Depression Prediction System

## Overview

This project is a machine learning-based system designed to predict whether a student may be experiencing patterns associated with depression based on different academic, lifestyle, and personal factors.

The project combines **data analysis, visualization, machine learning, and a web-based prediction interface**.

> **Disclaimer:** This application is intended for educational and screening purposes only. It does not provide a medical diagnosis and should not replace professional mental-health assessment.

## Project Features

- Data cleaning and preprocessing
- Exploratory Data Analysis (EDA)
- Data visualization
- Logistic Regression classification
- Student depression prediction
- Interactive Tableau dashboard
- Streamlit web application
- Deployment through GitHub and Streamlit

## Dataset Features

The model uses factors including:

- Age
- Academic Pressure
- Study Satisfaction
- Study Hours
- Financial Stress
- Gender
- Sleep Duration
- Dietary Habits
- Suicidal Thoughts
- Family History of Mental Illness

Categorical variables were transformed using one-hot encoding before being used by the machine learning model.

## Machine Learning Model

A **Logistic Regression** model was trained to classify the prediction target.

The trained model was exported using Python's `pickle` module and integrated into the Streamlit application.

The application accepts user input, processes the information according to the same feature structure used during training, and sends the resulting data to the trained model for prediction.

## Tableau Dashboard

The data was analyzed and visualized using Tableau. The dashboard contains three main sections.

### Summary

https://prod-ch-a.online.tableau.com/t/davidcrypto1223-95a30e8474/views/Studentdepressiondashoard/Summary?:origin=card_share_link&:embed=n

### Overview

https://prod-ch-a.online.tableau.com/t/davidcrypto1223-95a30e8474/views/Studentdepressiondashoard/Overview?:origin=card_share_link&:embed=n

### Details

https://prod-ch-a.online.tableau.com/t/davidcrypto1223-95a30e8474/views/Studentdepressiondashoard/Details?:origin=card_share_link&:embed=n

## Streamlit Application

The trained machine learning model was deployed using Streamlit.

The application allows users to provide information about a student and receive a prediction through an interactive web interface.

### Live Application

https://student-depression-project.streamlit.app

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Jupyter Notebook
- Tableau
- Streamlit
- Git
- GitHub

## Project Structure

```text
Student-Depression-Project/
│
├── app.py
├── prediction.py
├── model.pkl
├── requirements.txt
├── README.md
│
├── data/
│   └── dataset.csv
│
└── notebooks/
    └── student_depression_analysis.ipynb
