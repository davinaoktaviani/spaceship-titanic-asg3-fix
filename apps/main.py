import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import pickle
import pandas as pd

st.title("ASG 04 MD - Davina - Spaceship Titanic Model Deployment")

pipeline = pickle.load(open("models/pipeline.pkl", "rb"))

# input user
Age = st.number_input("Age",0,100,30)
RoomService = st.number_input("RoomService",0,5000,0)
FoodCourt = st.number_input("FoodCourt",0,5000,0)
ShoppingMall = st.number_input("ShoppingMall",0,5000,0)
Spa = st.number_input("Spa",0,5000,0)
VRDeck = st.number_input("VRDeck",0,5000,0)

HomePlanet = st.selectbox("HomePlanet",["Europa","Earth","Mars"])
CryoSleep = st.selectbox("CryoSleep",[True,False])
Destination = st.selectbox("Destination",["TRAPPIST-1e","55 Cancri e","PSO J318.5-22"])
VIP = st.selectbox("VIP",[True,False])
Deck = st.selectbox("Deck",["A","B","C","D","E","F","G","T"])
Side = st.selectbox("Side",["P","S"])
Cabin_num = st.number_input("Cabin Number",0,2000,120)

TotalSpending = RoomService + FoodCourt + ShoppingMall + Spa + VRDeck
Group_size = 1

input_data = pd.DataFrame({
    "HomePlanet":[HomePlanet],
    "CryoSleep":[CryoSleep],
    "Destination":[Destination],
    "VIP":[VIP],
    "Deck":[Deck],
    "Side":[Side],
    "Age":[Age],
    "RoomService":[RoomService],
    "FoodCourt":[FoodCourt],
    "ShoppingMall":[ShoppingMall],
    "Spa":[Spa],
    "VRDeck":[VRDeck],
    "Cabin_num":[Cabin_num],
    "Group_size":[Group_size],
    "TotalSpending":[TotalSpending]
})

if st.button("Predict"):
    pred = pipeline.predict(input_data)

    if pred[0] == 1:
        st.success("Passenger Transported")
    else:
        st.error("Passenger Not Transported")