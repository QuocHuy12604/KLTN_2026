import requests

API_KEY = "eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6IjVjMmFkMzBiMGMwYjQ4YTVhNWUwMTYxYTZlZTM0Y2NmIiwiaCI6Im11cm11cjY0In0="

HUE_VIEWBOX = "107.45,16.60,107.75,16.30"

def geocode_address(address):

    address = address.strip()

    search_queries = [
        address,
        f"{address}, Huế",
        f"{address}, Thành phố Huế",
        f"{address}, Thừa Thiên Huế",
        f"{address}, Huế, Việt Nam",
    ]

    url = "https://nominatim.openstreetmap.org/search"

    headers = {
        "User-Agent": "HueTrafficAI/1.0"
    }

    for query in search_queries:

        params = {
            "q": query,
            "format": "json",
            "limit": 5,
            "countrycodes": "vn",
            "viewbox": HUE_VIEWBOX,
            "bounded": 1,
            "addressdetails": 1
        }

        try:
            response = requests.get(
                url,
                params=params,
                headers=headers,
                timeout=10
            )

            data = response.json()

            if len(data) > 0:
                item = data[0]

                lat = float(item["lat"])
                lon = float(item["lon"])

                return {
                    "coords": [lon, lat],
                    "name": item.get("display_name", query)
                }

        except Exception as e:
            print("Geocode error:", e)

    return None


def get_route_by_address(start_address, end_address):

    start_result = geocode_address(start_address)
    end_result = geocode_address(end_address)

    if not start_result or not end_result:

        return f"""
Không tìm thấy địa chỉ tại Huế.

Điểm đi:
{start_address}

Điểm đến:
{end_address}

Gợi ý:
- Nhập rõ số nhà + tên đường
- Ví dụ: 174 Bà Triệu Huế
- Ví dụ: 77 Nguyễn Huệ Huế
"""

    start_coords = start_result["coords"]
    end_coords = end_result["coords"]

    url = "https://api.openrouteservice.org/v2/directions/driving-car"

    headers = {
        "Authorization": API_KEY,
        "Content-Type": "application/json"
    }

    body = {
        "coordinates": [
            start_coords,
            end_coords
        ],
        "instructions": True,
        "language": "vi"
    }

    try:

        response = requests.post(
            url,
            json=body,
            headers=headers,
            timeout=15
        )

        data = response.json()

        if "routes" not in data:
            return f"Lỗi route API: {data}"

        route_data = data["routes"][0]

        summary = route_data["summary"]

        distance_km = round(
            summary["distance"] / 1000,
            2
        )

        duration_min = round(
            summary["duration"] / 60,
            2
        )

        steps = route_data["segments"][0].get(
            "steps",
            []
        )

        instructions = []

        for index, step in enumerate(
            steps,
            start=1
        ):

            instruction = step.get(
                "instruction",
                ""
            )

            distance = round(
                step.get("distance", 0) / 1000,
                2
            )

            if instruction:

                instructions.append(
                    f"{index}. {instruction} ({distance} km)"
                )

        instruction_text = "\n".join(
            instructions
        )

        if not instruction_text:

            instruction_text = (
                "Không có dữ liệu hướng dẫn chi tiết."
            )

        return f"""
Tuyến đường từ:
{start_address}

Đến:
{end_address}

Hướng dẫn di chuyển:

{instruction_text}

Khoảng cách:
{distance_km} km

Thời gian di chuyển:
Khoảng {duration_min} phút
"""

    except Exception as e:

        return f"Lỗi route API: {e}"