import requests

def get_hue_weather():
    url = (
        "https://api.open-meteo.com/v1/forecast"
        "?latitude=16.4637"
        "&longitude=107.5909"
        "&current=temperature_2m,relative_humidity_2m,rain,weather_code,wind_speed_10m"
        "&hourly=precipitation_probability,precipitation,visibility"
        "&timezone=Asia%2FBangkok"
    )

    response = requests.get(url)
    data = response.json()

    current = data["current"]
    hourly = data["hourly"]

    temperature = current["temperature_2m"]
    humidity = current["relative_humidity_2m"]
    rain = current["rain"]
    weather_code = current["weather_code"]
    wind_speed = current["wind_speed_10m"]

    rain_probability = hourly["precipitation_probability"][0]
    precipitation = hourly["precipitation"][0]
    visibility = hourly["visibility"][0]

    return f"""
Thời tiết hiện tại tại Huế:
- Nhiệt độ: {temperature}°C
- Độ ẩm: {humidity}%
- Lượng mưa hiện tại: {rain} mm
- Xác suất mưa giờ hiện tại: {rain_probability}%
- Lượng mưa dự báo giờ hiện tại: {precipitation} mm
- Tốc độ gió: {wind_speed} km/h
- Tầm nhìn: {visibility} m
- Mã thời tiết: {weather_code}
"""