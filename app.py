import streamlit as st
import requests
from dotenv import load_dotenv
import os

load_dotenv() # It will check if there is any dotenv file in the current folder or not and then it will load all the variables of the .env files

# Streamlit converts the python code into html,css and then gives the response so it takes more time to load

st.set_page_config(page_title='Weather App',page_icon='🌦️')

API_KEY = os.getenv('WEATHER_API_KEY')

st.title("Weather App 🌦️")

st.write("Enter the city name and click the button to fetch the Weather Data")

city = st.text_input("Enter the city name : ").strip() # It removes the spaces from the input 
# st.chat_input("Enter the city name : ")

API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

if(st.button("Fetch Weather Data")):
    response = requests.get(API_URL)  # API will return the response
    # print(response)  200 - Success
    if(response.status_code == 200):
        data = response.json() # It is used to parse the json data from this response
        # print(data)

        st.success("Weather Data fetched Successfully")

        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        weather = data['weather'][0]['main']
        name = data['name']
        country = data['sys']['country']

        # print("temperature :",temperature)
        # print("humidity :",humidity)
        # print("wind_speed : ",wind_speed)
        # print("weather : ",weather)
        # print("name of the city : ",city)
        # print("name of the country :",country)


        # st.write(f'temperature : {temperature}')
        # st.write(f'humidity : {humidity}')
        # st.write(f'wind_speed : {wind_speed}')
        # st.write(f'weather : weather')
        # st.write(f'Name of the city : {city}')
        # st.write(f'Name of the country : {country}')

    
        # st.metric() # It used to display the numerical data In good UI

        st.subheader(f'Weather for {name}, {country}')

        col1, col2 = st.columns(2) # This function returns tuple
        col3, col4 = st.columns(2) # It creates one Row at a time
        # col5, col6 = st.columns(2)
        # row = st.row(1)

        # st.metric('Temperature', f'{temperature}°C')
        # st.metric('humidity', f'{humidity}%')
        # st.metric('wind_speed', f'{wind_speed}m/s')
        # st.metric('weather', f'{weather}')
        # st.metric('Name of the city', f'{city}')
        # st.metric('Name of the country', f'{country}')

        col1.metric('Temperature', f'🌡️{temperature}°C')
        col2.metric('humidity', f'💦{humidity}%')
        col3.metric('wind_speed', f'🍃{wind_speed}m/s')
        col4.metric('weather', f'⛅{weather}')
        # col5.metric('Name of the city', f'{city}')
        # col6.metric('Name of the country', f'{country}')
    
    else:
        st.error('Invalid City Name') # Used to display the errror
    