from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Get your API key from OpenWeatherMap (https://openweathermap.org/api)
# Sign up for free and get your API key
OPENWEATHER_API_KEY = os.environ.get('OPENWEATHER_API_KEY', 'da4051d97dfd287501be1c47f102b318')

@app.route('/api/weather', methods=['GET'])
def get_weather():
    try:
        # Get latitude and longitude from query parameters
        lat = request.args.get('lat')
        lon = request.args.get('lon')

        if not lat or not lon:
            return jsonify({'error': 'Latitude and longitude are required'}), 400

        # Call OpenWeatherMap One Call API 3.0
        # Note: One Call API 3.0 requires a paid subscription
        # Using alternative: Current Weather + 5-day forecast (free tier)

        # Get current weather
        current_url = f'https://api.openweathermap.org/data/2.5/weather'
        current_params = {
            'lat': lat,
            'lon': lon,
            'appid': OPENWEATHER_API_KEY,
            'units': 'metric'
        }
        current_response = requests.get(current_url, params=current_params)
        current_data = current_response.json()

        if current_response.status_code != 200:
            return jsonify({'error': 'Failed to fetch weather data', 'details': current_data}), 500

        # Get hourly and daily forecast
        forecast_url = f'https://api.openweathermap.org/data/2.5/forecast'
        forecast_params = {
            'lat': lat,
            'lon': lon,
            'appid': OPENWEATHER_API_KEY,
            'units': 'metric'
        }
        forecast_response = requests.get(forecast_url, params=forecast_params)
        forecast_data = forecast_response.json()

        if forecast_response.status_code != 200:
            return jsonify({'error': 'Failed to fetch forecast data', 'details': forecast_data}), 500

        # Get geocoding for location name
        location_name = f"{current_data.get('name', 'Unknown')}, {current_data.get('sys', {}).get('country', '')}"

        # Parse current weather
        current_weather = {
            'temp': current_data['main']['temp'],
            'feels_like': current_data['main']['feels_like'],
            'condition': current_data['weather'][0]['main'],
            'description': current_data['weather'][0]['description'],
            'humidity': current_data['main']['humidity'],
            'wind_speed': current_data['wind']['speed'],
            'visibility': current_data.get('visibility', 10000),
            'pressure': current_data['main']['pressure']
        }

        # Parse hourly forecast (next 24 hours, 3-hour intervals from free API)
        hourly_forecast = []
        for item in forecast_data['list'][:8]:  # Next 24 hours (8 x 3-hour intervals)
            dt = datetime.fromtimestamp(item['dt'])
            hourly_forecast.append({
                'time': dt.strftime('%I %p'),
                'temp': item['main']['temp'],
                'condition': item['weather'][0]['main'],
                'description': item['weather'][0]['description'],
                'humidity': item['main']['humidity']
            })

        # Parse daily forecast (aggregate 3-hour data into daily)
        daily_forecast = []
        daily_temps = {}

        for item in forecast_data['list']:
            dt = datetime.fromtimestamp(item['dt'])
            date_key = dt.strftime('%Y-%m-%d')

            if date_key not in daily_temps:
                daily_temps[date_key] = {
                    'temps': [],
                    'conditions': [],
                    'descriptions': [],
                    'humidity': [],
                    'wind_speed': []
                }

            daily_temps[date_key]['temps'].append(item['main']['temp'])
            daily_temps[date_key]['conditions'].append(item['weather'][0]['main'])
            daily_temps[date_key]['descriptions'].append(item['weather'][0]['description'])
            daily_temps[date_key]['humidity'].append(item['main']['humidity'])
            daily_temps[date_key]['wind_speed'].append(item['wind']['speed'])

        # Create daily forecast from aggregated data
        for date_key in sorted(daily_temps.keys())[:10]:  # Limit to 10 days
            dt = datetime.strptime(date_key, '%Y-%m-%d')
            day_data = daily_temps[date_key]

            # Determine the most common condition
            most_common_condition = max(set(day_data['conditions']), key=day_data['conditions'].count)
            condition_index = day_data['conditions'].index(most_common_condition)

            if dt.date() == datetime.now().date():
                date_str = "Today"
            elif dt.date() == (datetime.now().date().replace(day=datetime.now().day + 1)):
                date_str = "Tomorrow"
            else:
                date_str = dt.strftime('%a, %b %d')

            daily_forecast.append({
                'date': date_str,
                'temp_max': max(day_data['temps']),
                'temp_min': min(day_data['temps']),
                'condition': most_common_condition,
                'description': day_data['descriptions'][condition_index],
                'humidity': sum(day_data['humidity']) // len(day_data['humidity']),
                'wind_speed': sum(day_data['wind_speed']) / len(day_data['wind_speed'])
            })

        # Build response
        response_data = {
            'location': location_name,
            'current': current_weather,
            'hourly': hourly_forecast,
            'daily': daily_forecast
        }

        return jsonify(response_data), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)