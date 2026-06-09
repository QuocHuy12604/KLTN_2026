import json
import os
from openai import OpenAI
import pandas as pd
from difflib import get_close_matches
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

DEFAULT_START = "77 Nguyễn Huệ Huế"
locations = pd.read_csv(
    "data/hue_locations.csv"
)

LOCATION_MAP = {
    row["name"].lower(): row["address"]
    for _, row in locations.iterrows()
}
def normalize_location(location):

    if not location:
        return location

    location = (
        location.lower()
        .strip()
    )

    if location in LOCATION_MAP:
        return LOCATION_MAP[location]

    matches = get_close_matches(
        location,
        LOCATION_MAP.keys(),
        n=1,
        cutoff=0.4
    )

    if matches:
        return LOCATION_MAP[matches[0]]

    return location
def extract_route_locations_llm(prompt):

    system_prompt = """
Bạn là bộ trích xuất địa điểm.

Hãy tìm điểm đi và điểm đến trong câu hỏi.

Trả về JSON:

{
    "start": "...",
    "end": "..."
}

Nếu không có điểm đi thì đặt start = null.

Chỉ trả JSON.
"""

    try:

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        result = json.loads(
            response.choices[0].message.content
        )
        start = normalize_location(
            result.get("start")
        )

        end = normalize_location(
            result.get("end")
)
        return start, end

    except:

        text = prompt.lower()

        if "từ" in text and "đến" in text:

            start = (
                text.split("từ", 1)[1]
                .split("đến", 1)[0]
                .strip()
            )

            end = (
                text.split("đến", 1)[1]
                .strip()
            )

            return start, end

        if "từ" in text and "tới" in text:

            start = (
                text.split("từ", 1)[1]
                .split("tới", 1)[0]
                .strip()
            )

            end = (
                text.split("tới", 1)[1]
                .strip()
            )

            return start, end

        if "đến" in text:

            end = (
                text.split("đến", 1)[1]
                .strip()
            )

            return (
                DEFAULT_START,
                end
            )

        if "tới" in text:

            end = (
                text.split("tới", 1)[1]
                .strip()
            )

            return (
                DEFAULT_START,
                end
            )

        return None, None
    