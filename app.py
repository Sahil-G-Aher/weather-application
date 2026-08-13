import requests
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(page_title="Hawa Paani ka haal dekho mere laal ", page_icon="😶‍🌫️")

st.title("⛅Today's Weather Forecast")

st.write("enter the city name and click on the button to get weather data")

city = st.text_input("Enter the city name", placeholder="e.g. Delhi, mumbai")

API_KEY = os.getenv("WEATHER_API_KEY")

API_URL =f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric'

if(st.button("have ki baat jaano")):
    response = requests.get(API_URL)
    if response.status_code == 200:
        st.success("Request successful! Showing Weather data: ")
        data = response.json()
        if data:
            print('request fetched successfully')
        # print(data)
        # st.write(data)
        
        
        #Extracting the weather data in variables

        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]
        country = data["sys"]["country"]
        Name = data["name"]

        # st.write(temperature, humidity, weather)


        # st.write(f'Temperature: {temperature}°C \nWeather: {weather} \nHumidity: {humidity}%')

    # this will work but will have everything in one line and not look good on the page. So we will use the below method to display the data in a better way.


        # st.write(f'Temperature: {temperature}°C')
        # st.write(f'Weather: {weather}')
        # st.write(f'Wind Speed: {wind_speed} m/s')
        # st.write(f'Humidity: {humidity}%')

        st.subheader(f'The Weather in {Name}, {country} :')

        col1, col2 = st.columns(2)
        col3, col4 = st.columns(2)
        #this creates 2 columns in the page and we can display the data in each column. This will look better on the page.

        #st.columns() method creates a list of columns and we can access each column using the index. For example, col1 is the first column and col2 is the second column. it creates a line of columns and we can choose to display how many columns we want in a line. For example, if we want to display 4 columns in a line, we can use st.columns(4) and it will create 4 columns in a line. 
        
        # We can also use st.columns([1,2,1]) to create columns of different widths. The numbers in the list represent the width of each column. For example, st.columns([1,2,1]) will create 3 columns where the first and third columns will have the same width and the second column will have double the width of the first and third columns.

        col1.metric('Temperature:', f'🌡️{temperature}°C')
        col2.metric('Weather:', f'☁️{weather}')
        col3.metric('Wind Speed:', f'💨{wind_speed} m/s')
        col4.metric('Humidity:', f'💧{humidity}%')
    
    else:
        st.error("City not found. Please enter a valid city name.")