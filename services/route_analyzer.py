import pandas as pd


def analyze_route(route_text):

    warnings = []

    route_text = route_text.lower()

    # Điểm kẹt xe
    try:

        hotspots = pd.read_csv(
            "data/diem_ket_xe.csv"
        )

        found = []

        for _, row in hotspots.iterrows():

            road = str(
                row["duong"]
            ).lower()

            if road in route_text:

                found.append(
                    f"{row['ten_diem']} ({row['duong']})"
                )

        if found:

            warnings.append(
                "🚗 Khu vực thường ùn tắc:\n\n• "
                + "\n• ".join(found)
    )

    except Exception as e:
        print(e)

    # Điểm ngập
    try:

        floods = pd.read_csv(
            "data/diem_ngap.csv"
        )

        found = []

        for _, row in floods.iterrows():

            road = str(
                row["duong"]
            ).lower()

            if road in route_text:

                found.append(
                    f"{row['vi_tri']} ({row['duong']})"
                )

        if found:

            warnings.append(
                "🌧️ Khu vực có nguy cơ ngập:\n\n• "
                + "\n• ".join(found)
)

    except Exception as e:
        print(e)

    # Camera giao thông
    try:

        cameras = pd.read_csv(
            "data/camera_hue.csv"
        )

        found = []

        for _, row in cameras.iterrows():

            road = str(
                row["duong"]
            ).lower()

            if road in route_text:

                found.append(
                    f"{row['ten_camera']} ({row['duong']})"
                )

        if found:

           warnings.append(
            "📷 Camera giao thông trên tuyến:\n\n• "
            + "\n• ".join(found)
        )

    except Exception as e:
        print(e)

    # Bãi đỗ xe
    try:

        parking = pd.read_csv(
            "data/bai_do_xe.csv"
        )

        found = []

        for _, row in parking.iterrows():

            road = str(
                row["dia_chi"]
            ).lower()

            if road in route_text:

                found.append(
                    row["ten_bai_do"]
                )

        if found:

            warnings.append(
                "🅿️ Bãi đỗ xe gần tuyến:\n\n• "
                + "\n• ".join(found)
            )

    except Exception as e:
        print(e)

    if not warnings:

        return (
            "Không phát hiện cảnh báo đặc biệt trên tuyến."
        )

    return "\n\n".join(warnings)