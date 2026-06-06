import os
import pandas as pd

CSV_FOLDER = "data"


def read_all_csv():

    all_data = ""

    if not os.path.exists(CSV_FOLDER):
        return "Không có thư mục data"

    for file in os.listdir(CSV_FOLDER):

        if file.endswith(".csv"):

            try:

                path = os.path.join(CSV_FOLDER, file)

                df = pd.read_csv(path)

                all_data += f"\n===== {file} =====\n"

                all_data += df.head(20).to_string()

            except Exception as e:

                all_data += f"\nLỗi file {file}: {e}\n"

    return all_data[:5000]