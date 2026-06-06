import requests

OPENWEATHER_API_KEY = "ae333e044cf1d7adfd3c1c24b818b976"

def get_hue_air_quality(lat=16.4637, lon=107.5909):

    url = "http://api.openweathermap.org/data/2.5/air_pollution"

    params = {
        "lat": lat,
        "lon": lon,
        "appid": OPENWEATHER_API_KEY
    }

    response = requests.get(url, params=params)

    data = response.json()

    if "list" not in data:

        return "Không lấy được dữ liệu chất lượng không khí."

    item = data["list"][0]

    aqi = item["main"]["aqi"]

    components = item["components"]

    return {

        "aqi": aqi,

        "pm2_5": components.get("pm2_5"),

        "pm10": components.get("pm10"),

        "co": components.get("co"),

        "no2": components.get("no2")

    }