# CLI Weather App ⛅

A robust, simple Command Line Interface (CLI) weather application written in Python. It fetches real-time weather information for any given city worldwide using the **Open-Meteo API** (No API key required!).

This project was built focusing on clean code principles, proper error handling, and easy readability.

## Features

- **Real-time Weather Data:** Fetches right-now data including temperature and wind speed.
- **Geocoding Support:** Simply type the name of the city, and the app will find the coordinates automatically.
- **No API Key Required:** Uses open-source APIs to avoid rate limits or key management.
- **Clean Structure:** Follows PEP-8 guidelines and features concise inline documentation.

## Requirements

- Python 3.6+
- `requests` library

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/weather-app.git
   cd weather-app
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Simply run the script via Python, passing the city name as an argument.

```bash
python weather.py London
```

You can also pass multi-word cities without quotes:

```bash
python weather.py New York
```

### Example Output

```text
--- Weather in New York, United States ---
Temperature: 15.2°C
Wind Speed:  10.5 km/h
Time of Day: Day
-----------------------------------
```

## How It Works

1. The script takes the city name from the command line arguments.
2. It sends a GET request to the **Open-Meteo Geocoding API** to fetch the latitude and longitude.
3. Using those coordinates, it queries the **Open-Meteo Weather API** to pull current meteorological conditions.
4. Finally, it cleanly formats and prints the results to the console.

## License

This project is licensed under the MIT License - see the LICENSE file for details.
