import streamlit as st
import joblib
import pandas as pd

# Model load karo
model = joblib.load("decsion_tree_water_model.pkl")

st.title("💧 Water Potability Predictor")
st.write("check the water quality through Decision Tree Algorithm ")

st.header("put water values:")

ph = st.number_input("pH Level", min_value=0.0, max_value=14.0, value=7.0)
hardness = st.number_input("Hardness", min_value=0.0, value=200.0)
solids = st.number_input("Solids", min_value=0.0, value=20000.0)
chloramines = st.number_input("Chloramines", min_value=0.0, value=7.0)
sulfate = st.number_input("Sulfate", min_value=0.0, value=330.0)
conductivity = st.number_input("Conductivity", min_value=0.0, value=420.0)
organic_carbon = st.number_input("Organic Carbon", min_value=0.0, value=14.0)
trihalomethanes = st.number_input("Trihalomethanes", min_value=0.0, value=66.0)
turbidity = st.number_input("Turbidity", min_value=0.0, value=4.0)

if st.button("start Prediction "):
    input_data = pd.DataFrame([[ph, hardness, solids, chloramines, sulfate, 
                                  conductivity, organic_carbon, trihalomethanes, turbidity]],
                                columns=['ph', 'Hardness', 'Solids', 'Chloramines', 'Sulfate',
                                         'Conductivity', 'Organic_carbon', 'Trihalomethanes', 'Turbidity'])
    
    prediction = model.predict(input_data)
    
    if prediction[0] == 1:
        st.success("✅ This water is potable")
    else:
        st.error("❌ This water is non-potable")