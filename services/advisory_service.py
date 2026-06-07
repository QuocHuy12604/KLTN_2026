def build_advisory(
    weather_data,
    air_data,
    traffic_data
):

    warnings = []

    try:

        if weather_data.get("rain", 0) > 5:

            warnings.append(
                "🌧️ Đang có mưa, cần giảm tốc độ khi di chuyển."
            )

        if weather_data.get("wind_speed", 0) > 25:

            warnings.append(
                "💨 Gió mạnh, cần chú ý khi điều khiển xe máy."
            )

    except:
        pass

    try:

        aqi = air_data.get(
            "aqi",
            0
        )

        if aqi >= 4:

            warnings.append(
                "😷 Chất lượng không khí không tốt, nên đeo khẩu trang."
            )

    except:
        pass

    try:

        speed = traffic_data.get(
            "toc_do_hien_tai",
            0
        )

        free_speed = traffic_data.get(
            "toc_do_tu_do",
            1
        )

        if speed < free_speed * 0.5:

            warnings.append(
                "🚗 Giao thông đang đông, có nguy cơ ùn tắc."
            )

    except:
        pass

    if not warnings:

        return (
            "✅ Điều kiện giao thông hiện tại tương đối thuận lợi."
        )

    return "\n".join(
        warnings
    )