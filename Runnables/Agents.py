#First step  - loading all the libraries 
from dotenv import load_dotenv
load_dotenv()

import os 
import requests

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langchain_core.messages import HumanMessage , ToolMessage
from tavily import TavilyClient


# now create some tools 

# Weather Tool 


@tool
def get_weather(city : str) -> str :
    """Get Current Weather of a city """
    API_KEY = os.getenv("dbdc550e76f57d48ee97a83d9f9cd6cd")
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city},IN&appid={API_KEY}&units=metric"

    response = requests.get(url)
    data = response.json()


    if str(data.get("cod")) != "200":
        return f"Error: {data.get('message', 'Could not fetch weather')}"
    
    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]
    
    return f"Weather in {city}: {desc}, {temp}°C"

print(get_weather.invoke("Bhopal"))