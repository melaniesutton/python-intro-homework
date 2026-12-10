import os
import requests
import sys

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")
API_URL = "https://api.restcountries.com/countries/v5"

headers = { "Authorization": f"Bearer {API_KEY}" }
params = {
    "response_fields": "names.common,capitals,region,population,area",
    "limit": 10
}

try:
    response = requests.get(API_URL, params=params, headers=headers)
    response.raise_for_status()
    print(response.json())
except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")
except requests.exceptions.RequestException as e:
    print(f"Network Error: {e}")
    sys.exit()

parsed_countries = []

for country in parsed_countries:
    new_entry = {}
    new_entry = country.get("capitals")
    new_entry["name"] = country["names"]["common"]
    new_entry["population"] = country['population']
    if country ["capitals"]:
        new_entry["capital"] = country["capitals"][0]["name"] if new_entry else "N/A"
    new_entry["region"] = country["region"]
    print(new_entry)

    parsed_countries.append(new_entry)


while True:
    print("=== Country Explorer ===")
    print("1. Search by name")
    print("2. Filter by region")
    print("3. Quit")
    option = input("Choose an option (1-3):").strip()

    # Search by name
    if option == "1":
        input_name = input("Please enter a name ").strip().casefold()
        match = [country for country in parsed_countries if input_name in country['name'].casefold()]
        if match:
            for country in match:
                print(f"{country['name']} - Capital: {country['capital']} | Region: {country['region']} | Population: {country['population']}")
        else:
            print("No countries found.")

    # Filter by region
    elif option == "2":
        input_region = input("Please enter a region ").strip().casefold()
        match = [country for country in parsed_countries if country['region'].casefold() == input_region]
        match.sort(key=lambda x: x['population'],reverse=True)
        if match:
            for country in match:
                print(f"{country['name']} - Capital: {country['capital']} | Region: {country['region']} | Population: {country['population']}")
        else:
            print("No country found in that region.")

    # Quit menu
    elif option == "3":
        print("Goodbye! Thanks for using Country Explorer.")
        break   

    else:
        print("Invalid option. Please choose between 1 and 3.")