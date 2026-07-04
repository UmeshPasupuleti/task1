import streamlit as st

st.set_page_config(page_title="Temperature Converter", page_icon="🌡️")

st.title("🌡️ Temperature Converter")
st.write("Convert temperatures between Celsius, Fahrenheit, and Kelvin.")

# Input
temperature = st.number_input("Enter Temperature", value=0.0)

from_unit = st.selectbox(
    "From",
    ["Celsius", "Fahrenheit", "Kelvin"]
)

to_unit = st.selectbox(
    "To",
    ["Celsius", "Fahrenheit", "Kelvin"]
)

# Conversion Function
def convert_temp(temp, from_unit, to_unit):
    # Convert to Celsius first
    if from_unit == "Celsius":
        c = temp
    elif from_unit == "Fahrenheit":
        c = (temp - 32) * 5 / 9
    elif from_unit == "Kelvin":
        c = temp - 273.15

    # Convert Celsius to target unit
    if to_unit == "Celsius":
        return c
    elif to_unit == "Fahrenheit":
        return (c * 9 / 5) + 32
    elif to_unit == "Kelvin":
        return c + 273.15

# Convert Button
if st.button("Convert"):
    # Kelvin validation
    if from_unit == "Kelvin" and temperature < 0:
        st.error("Kelvin temperature cannot be negative.")
    else:
        result = convert_temp(temperature, from_unit, to_unit)
        st.success(f"Converted Temperature: **{result:.2f} {to_unit}**")