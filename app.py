import streamlit as st
import pickle
from datetime import datetime

st.set_page_config(page_title="Flight Price Predictor", page_icon="✈️")
st.title("✈️ Flight Price Predictor")
st.write("Apni flight ki details daalo, main price predict kar dungi")

model = pickle.load(open("flight_rf.pkl", "rb"))

source = st.selectbox("Source", ["Delhi", "Kolkata", "Mumbai", "Chennai", "Banglore"])
destination = st.selectbox("Destination", ["Cochin", "Delhi", "New Delhi", "Hyderabad", "Kolkata", "Banglore"])
airline = st.selectbox("Airline", ["IndiGo", "Air India", "Jet Airways", "SpiceJet", "Vistara", "GoAir", "Multiple carriers"])
total_stops = st.selectbox("Total Stops", [0, 1, 2, 3])

journey_date = st.date_input("Journey Date", datetime.today())
dep_time = st.time_input("Departure Time")
arr_time = st.time_input("Arrival Time")

if st.button("Predict Price"):
    dur_hour = abs(arr_time.hour - dep_time.hour)
    dur_min = abs(arr_time.minute - dep_time.minute)

    features = [total_stops, journey_date.day, journey_date.month,
                dep_time.hour, dep_time.minute, arr_time.hour, arr_time.minute,
                dur_hour, dur_min]

    airlines = ['Air India','GoAir','IndiGo','Jet Airways','Jet Airways Business',
                'Multiple carriers','Multiple carriers Premium economy','SpiceJet',
                'Trujet','Vistara','Vistara Premium economy']
    for a in airlines:
        features.append(1 if airline == a else 0)

    sources = ['Chennai','Delhi','Kolkata','Mumbai']
    for s in sources:
        features.append(1 if source == s else 0)

    destinations = ['Cochin','Delhi','Hyderabad','Kolkata','New Delhi']
    for d in destinations:
        features.append(1 if destination == d else 0)

    prediction = model.predict([features])
    st.success(f"Predicted Flight Price: ₹ {round(prediction[0], 2)}")
