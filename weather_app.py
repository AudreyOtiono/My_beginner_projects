import requests

city_name = input("Type a specific city you would like to get a weather forecast for: ").title()
geo_coor_link = "https://geocoding-api.open-meteo.com/v1/search?name=" + city_name
city_coordinates = requests.get(geo_coor_link)
stored_city_coor = city_coordinates.json()
city_lat = stored_city_coor['results'][0]['latitude']
city_long = stored_city_coor['results'][0]['longitude']
# print(f"the latitude: {city_lat} while the longitude: {city_long}")

city_weather_info = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={city_lat}&longitude={city_long}&daily=weather_code")
stored_city_info = city_weather_info.json()
weather_determinant = int(stored_city_info['daily']['weather_code'][0])

print(weather_determinant)

if weather_determinant == 0:
    print(f"There will be clear sky today in {city_name}")
elif weather_determinant == 1 or weather_determinant == 2 or weather_determinant == 3:
    print(f"There will partly be cloudy skies today in {city_name}")
elif weather_determinant == 61 or weather_determinant == 63 or weather_determinant == 65:
    print(f"There will be rain today in {city_name}")
elif weather_determinant == 95:
    print(f"There will be Thunderstorms today in {city_name}")
elif weather_determinant <= 45 or weather_determinant <= 48:
    print(f"There will be foggy skies today in {city_name}")
elif weather_determinant <= 51 or weather_determinant <= 55:
    print(f"There will be drizzling today in {city_name}")
else:
    print(f"There will be unusual weather today in {city_name}")

# if 0 = Clear sky ☀️
# 1, 2, 3 = Partly cloudy 🌤️
# 61, 63, 65 = Rain 🌧️
# 95 = Thunderstorm ⛈️

"""
Okay, so here is Audrey's imagination of how a coding simple web app should work:
1. It should receive input from the user of the city they would like to know the weather on
2. the code sends a request to the weather api about using its resources
3. it passes its information into the api
4. the api returns an output which is stored as a json object
5. the json object which is a dictionary is then picked out to obtain the necessary information the user wants
"""
