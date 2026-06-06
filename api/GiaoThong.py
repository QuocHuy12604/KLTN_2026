import requests

TOMTOM_API_KEY = "RkdXX8YpzJxox1d6mvlgZ6XrpRrwTw6P"

def get_traffic_flow(lat=16.4637, lon=107.5909):

    url = "https://api.tomtom.com/traffic/services/4/flowSegmentData/absolute/10/json"

    params = {
        "point": f"{lat},{lon}",
        "key": TOMTOM_API_KEY
    }

    response = requests.get(url, params=params)

    data = response.json()

    if "flowSegmentData" not in data:

        return "Không lấy được dữ liệu"

    flow = data["flowSegmentData"]

    return {

        "toc_do_hien_tai": flow.get("currentSpeed"),

        "toc_do_tu_do": flow.get("freeFlowSpeed"),

        "muc_do_tac_nghen": flow.get("confidence"),

        "thoi_gian_hien_tai": flow.get("currentTravelTime"),

        "thoi_gian_binh_thuong": flow.get("freeFlowTravelTime")

    }