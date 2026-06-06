from services.location_service import (
    extract_route_locations
)

from api.maps_api import (
    get_route_by_address
)


def get_route_from_prompt(prompt):

    try:

        start_address, end_address = (
            extract_route_locations(prompt)
        )

        if not start_address:
            return ""

        route_result = get_route_by_address(
            start_address,
            end_address
        )

        if (
            "không tìm thấy"
            in str(route_result).lower()
        ):
            return f"""
Không tìm thấy địa chỉ chính xác.

Điểm đi:
{start_address}

Điểm đến:
{end_address}
"""

        return route_result

    except Exception as e:

        return (
            f"Lỗi OpenRouteService API: {e}"
        )