import argparse
import sys
import requests

# Constants for API endpoints
GEOCODING_API_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_API_URL = "https://api.open-meteo.com/v1/forecast"

def get_coordinates(city_name):
    """
    Fetch latitude and longitude for a given city name.
    """
    # Set query parameters for geocoding API
    params = {
        "name": city_name,
        "count": 1,
        "language": "en",
        "format": "json"
    }
    
    # Send GET request to find the city
    response = requests.get(GEOCODING_API_URL, params=params)
    response.raise_for_status()
    data = response.json()
    
    # Check if city was found
    if "results" not in data or len(data["results"]) == 0:
        print(f"Error: Could not find coordinates for city '{city_name}'.")
        sys.exit(1)
        
    # Extract the first matching city's information
    city_info = data["results"][0]
    return city_info["latitude"], city_info["longitude"], city_info["name"], city_info.get("country", "Unknown")

def get_weather(lat, lon):
    """
    Fetch current weather passing latitude and longitude.
    """
    # Set query parameters for weather API
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": "true"
    }
    
    # Send GET request to fetch weather details
    response = requests.get(WEATHER_API_URL, params=params)
    response.raise_for_status()
    data = response.json()
    
    # Extract current weather data
    return data["current_weather"]

def display_weather(city, country, weather_data):
    """
    Format and print the weather information to the console.
    """
    # Print a decorative header
    print(f"\n--- Weather in {city}, {country} ---")
    
    # Print temperature and wind speed
    print(f"Temperature: {weather_data['temperature']}°C")
    print(f"Wind Speed:  {weather_data['windspeed']} km/h")
    
    # Check if it's day or night (1 for day, 0 for night)
    is_day = "Day" if weather_data.get("is_day") == 1 else "Night"
    print(f"Time of Day: {is_day}")
    print("-" * 35 + "\n")

def main():
    # Set up argument parser for CLI usage
    parser = argparse.ArgumentParser(description="A simple Python CLI weather application.")
    parser.add_argument("city", type=str, nargs="+", help="Name of the city to get weather for")
    
    # Parse the arguments provided by the user
    args = parser.parse_args()
    
    # Combine list of words into a single city name string
    city_name = " ".join(args.city)
    
    try:
        # Get coordinates for the requested city
        lat, lon, city, country = get_coordinates(city_name)
        
        # Get weather details for the coordinates
        weather_data = get_weather(lat, lon)
        
        # Display the results
        display_weather(city, country, weather_data)
        
    except requests.exceptions.RequestException as e:
        # Handle network or API connection issues
        print(f"Network error occurred: {e}")
        sys.exit(1)
    except Exception as e:
        # Handle any other unexpected errors
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
