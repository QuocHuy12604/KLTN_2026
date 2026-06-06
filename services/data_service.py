from utils.csv_loader import read_all_csv
from utils.txt_loader import read_all_txt


def load_internal_data():

    try:
        csv_data = str(
            read_all_csv()
        )
    except Exception as e:
        csv_data = f"Lỗi CSV: {e}"

    try:
        txt_data = str(
            read_all_txt()
        )
    except Exception as e:
        txt_data = f"Lỗi TXT: {e}"

    return txt_data, csv_data


def get_flood_points():

    try:

        csv_data = str(
            read_all_csv()
        )

        return csv_data

    except:
        return "Không có dữ liệu điểm ngập."


def get_parking_locations():

    try:

        csv_data = str(
            read_all_csv()
        )

        return csv_data

    except:
        return "Không có dữ liệu bãi đỗ xe."


def get_bus_routes():

    try:

        csv_data = str(
            read_all_csv()
        )

        return csv_data

    except:
        return "Không có dữ liệu tuyến xe buýt."