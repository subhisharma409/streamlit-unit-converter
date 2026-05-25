import streamlit as st

st.markdown("## Welcome to Unit Convertor App 🔄️")
st.markdown("###### *Click on left sidebar to choose conversion unit* ######")

unit=st.sidebar.selectbox("Enter the Conversion unit:- ",["Length","Weight","Temperature","Distance"])
st.subheader("Main Section")
col1,col2=st.columns(2)

# The base unit is meter
length_conversion = {
    "Meter":1,
    "Kilometer":1000,
    "Centimeter":0.01
}

#  The base unit is kilogram
weight_conversion={
    "Kilogram":1,
    "Gram":0.001,
    "Pound":0.453592
}

# The base unit is Meter
distance_conversion={
    "Meter":1,
    "Kilometer":1000,
    "Mile":1609.34,
    "Centimeter":0.01
}

if "history" not in st.session_state:
    st.session_state.history=[]

match unit:
    case "Length":
        with col1:
            value=st.number_input("Enter value you want to convert")
        with col2:
            from_factor=st.selectbox("Convert from: ",["Meter","Kilometer","Centimeter"])
            to_factor=st.selectbox("Convert to: ",["Meter","Kilometer","Centimeter"])

            actual_from = length_conversion[from_factor]
            actual_to = length_conversion[to_factor]

    case "Weight":
        with col1:
            value=st.number_input("Enter value you want to convert")
        with col2:
            from_factor=st.selectbox("Convert from: ",["Kilogram","Gram","Pound"])
            to_factor=st.selectbox("Convert to: ",["Kilogram","Gram","Pound"])

            actual_from=weight_conversion[from_factor]
            actual_to=weight_conversion[to_factor]
    
    case "Temperature":
        with col1:
            value=st.number_input("Enter value you want to convert")
        with col2:
            from_factor=st.selectbox("Convert from: ",["Celsius","Fahrenheit","Kelvin"])
            to_factor=st.selectbox("Convert to: ",["Celsius","Fahrenheit","Kelvin"])

    case "Distance":
        with col1:
            value=st.number_input("Enter value you want to convert")
        with col2:
            from_factor=st.selectbox("Convert from: ",["Meter","Kilometer","Centimeter","Mile"])
            to_factor=st.selectbox("Convert to: ",["Meter","Kilometer","Centimeter","Mile"])

            actual_from = distance_conversion[from_factor]
            actual_to = distance_conversion[to_factor]


convert=st.button("Convert")

if convert:
    if unit=="Temperature":

        if from_factor == "Celsius" and to_factor == "Fahrenheit":
            result = (value*9/5) + 32
            st.write(f"The converstion of {value} {from_factor} to {to_factor} is {result}") 
            st.success("Conversion successfull")
            st.session_state.history.append(f"The converstion of {value} {from_factor} to {to_factor} is {result}")
        elif from_factor == "Fahrenheit" and to_factor == "Celsius":
            result = (value-32)*5/9
            st.write(f"The converstion of {value} {from_factor} to {to_factor} is {result}") 
            st.success("Conversion successfull")
            st.session_state.history.append(f"The converstion of {value} {from_factor} to {to_factor} is {result}")
        elif from_factor == "Celsius" and to_factor == "Kelvin":
            result = value + 273.15
            st.write(f"The converstion of {value} {from_factor} to {to_factor} is {result}") 
            st.success("Conversion successfull")
            st.session_state.history.append(f"The converstion of {value} {from_factor} to {to_factor} is {result}")
        elif from_factor=="Kelvin" and to_factor=="Celsius":
            result= value-273.15
            st.write(f"The converstion of {value} {from_factor} to {to_factor} is {result}") 
            st.success("Conversion successfull")
            st.session_state.history.append(f"The converstion of {value} {from_factor} to {to_factor} is {result}")
    else:
        base_value=value*actual_from
        result=base_value/actual_to
        st.write(f"The converstion of {value} {from_factor} to {to_factor} is {result}") 
        st.success("Conversion successfull")
        st.session_state.history.append(f"The converstion of {value} {from_factor} to {to_factor} is {result}")

    
with st.expander("View calculation history: "):
    if st.session_state.history:

        for item in st.session_state.history:
            st.write(item)
    else:
        st.write("No calculation yet")

clear_history=st.button("Clear History")
if clear_history:
    st.session_state.history=[]
    st.success("History deleted successfully 🎉")
    st.rerun()



