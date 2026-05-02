import requests
import os 
from dotenv import load_dotenv

load_dotenv()

def get_weather (cities, units='metric'):
    api_key = os.getenv('OPENWEATHERAPI_KEY')
    unit_symbol = "°C" if units == 'metric' else "°F"

    for city in cities:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city.strip()}&appid={api_key}&units={units}"

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            temp = data['main']['temp']
            desc = data['weather'][0]['description']
            humidity = data['main']['humidity']
            name = data['name']

            print("-" * 30)
            print(f"Weather in {name}: ")
            print(f"Condition: {desc.capitalize()}")
            print(f"Temperature: {temp}{unit_symbol}")
            print(f"Humidity: {humidity}%")

        except requests.exceptions.HTTPError:
            print(f"Error couldnot find city '{city}'.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")


def main():
    print("---CLI_Weather_app---")

    raw_cities = input("Enter city names separated by commas: ")
    city_list = raw_cities.split(',')

    choice = input(f"Display in (C)elsius of (F)ahrenheit? ").strip().lower()
    unit_type = 'imperial' if choice == 'f' else 'metric'

    get_weather(city_list, unit_type)

if __name__ == "__main__":
    main()