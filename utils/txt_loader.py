import os

TXT_FOLDER = "docs_txt"


def read_all_txt():

    all_text = ""

    if not os.path.exists(TXT_FOLDER):
        return "Không có thư mục docs_txt"

    for file in os.listdir(TXT_FOLDER):

        if file.endswith(".txt"):

            try:

                path = os.path.join(TXT_FOLDER, file)

                with open(path, "r", encoding="utf-8") as f:

                    text = f.read()

                all_text += f"\n===== {file} =====\n"

                all_text += text[:10000]

            except Exception as e:

                all_text += f"\nLỗi file {file}: {e}\n"

    return all_text[:20000]