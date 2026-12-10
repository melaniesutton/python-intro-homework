import os
import requests
import sys

url = "https://api.restcountries.com/countries/v5?"
response_fields = "names.common,capitals,region,population"
limit_page = 100
api_key = os.environ.get("REST_COUNTRIES_API_KEY")
headers={'Authorization': f"Bearer {api_key}"}
offset = 0

try:
    while True:
        response=requests.get(url,params={"response_fields":response_fields,"limit":limit_page, "offset":offset})
        response.raise_for_status()
        data = response.json()
        countries = data["data"]["objects"]
        if not countries:
            break

except requests.exceptions.RequestException as e:
    print(f"Error fetching data: {e}")

parsed_countries = []

for country in parsed_countries:
    new_entry = {}
    new_entry["name"] = country["names"]["common"]
    new_entry["population"] = country["population"]
    if country ["capitals"]:
        new_entry["capital"] = country["capitals"][0]["name"]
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