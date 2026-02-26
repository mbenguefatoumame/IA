# app.py
import streamlit as st
import pandas as pd
import joblib

# -----------------------------
# 1️⃣ Charger le modèle
# -----------------------------
model = joblib.load("best_model.pkl")

st.title("🛡️ Détecteur de Malware PE")

st.write("Entrez les caractéristiques du fichier PE pour prédire s'il est malware ou safe (0 = Safe, 1 = Malware).")

# -----------------------------
# 2️⃣ Inputs utilisateur
# -----------------------------
AddressOfEntryPoint = st.number_input("AddressOfEntryPoint", min_value=0, value=0)
MajorLinkerVersion = st.number_input("MajorLinkerVersion", min_value=0, value=0)
MajorImageVersion = st.number_input("MajorImageVersion", min_value=0, value=0)
MajorOperatingSystemVersion = st.number_input("MajorOperatingSystemVersion", min_value=0, value=0)
DllCharacteristics = st.number_input("DllCharacteristics", min_value=0, value=0)
SizeOfStackReserve = st.number_input("SizeOfStackReserve", min_value=0, value=0)
NumberOfSections = st.number_input("NumberOfSections", min_value=0, value=0)

# -----------------------------
# 3️⃣ Préparer les données
# -----------------------------
input_data = pd.DataFrame([[
    AddressOfEntryPoint,
    MajorLinkerVersion,
    MajorImageVersion,
    MajorOperatingSystemVersion,
    DllCharacteristics,
    SizeOfStackReserve,
    NumberOfSections
]], columns=[
    "AddressOfEntryPoint",
    "MajorLinkerVersion",
    "MajorImageVersion",
    "MajorOperatingSystemVersion",
    "DllCharacteristics",
    "SizeOfStackReserve",
    "NumberOfSections"
])

# -----------------------------
# 4️⃣ Bouton de prédiction
# -----------------------------
if st.button("🔍 Prédire"):
    prediction = model.predict(input_data)[0]  # 0 ou 1
    st.write("Résultat de la prédiction :")
    st.write(prediction)  # affiche directement 0 ou 1