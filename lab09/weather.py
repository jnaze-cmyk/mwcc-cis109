import json
import requests
import argparse 

def get_coordinates(city):
    url = "https:nominatim.openstreetmap.org/search"

    params = {
        "q": city,
        "format": "json",
        "limit": 1
    }

    headers = {
        "User-Agent": "MWCC/1.0"
    }

    response = requests.get(
        url,
        params=params,
        headers=headers
    )

    data = response.json()[0]

    print(f"Status Code: {response.status_code}")
    print(f"Latitude: {data['lat']}")
    print(f"Longitude: {data['lon']}")

    return (data['lat'], data['lon'])

def get_noaa_endpoints(lat,lon):
    url = https://api.weather.gov/points/{lat},{lon}


response = requests.get( 
    url= 
    headers=headers)






data = response.json()

print(data["properties"]["forecast"])


'''return data["properties"]["periods"]'''


def get_forecast(url):
    response = requests.get(url)
    data = response.json()["properties"]["periods"]
    

    for period in data:
        print(period["name"])
    
    return data["properties"]["periods"]

get_coordinates("Gardner, MA")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-l", "--location", required=True, help="Location as City, State (e.g., --location=Gardner,MA)")
    parser.add_argument("-d", "--detailed", required=False ) 
    parser.add_argument("-w", "--week", required=False ) 
    args = parser.parse_args()

   