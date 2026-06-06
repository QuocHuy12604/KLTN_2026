import pandas as pd
from difflib import get_close_matches

DEFAULT_START = "77 Nguyễn Huệ Huế"

locations = pd.read_csv("data/hue_locations.csv")

LOCATION_MAP = {
    row["name"].lower(): row["address"]
    for _, row in locations.iterrows()
}


def normalize_location(location):

    location = location.lower().strip()

    if location in LOCATION_MAP:
        return LOCATION_MAP[location]
    matches = get_close_matches(
        location,
        LOCATION_MAP.keys(),
        n=1,
        cutoff=0.6
    )

    if matches:
        return LOCATION_MAP[matches[0]]

    return location


def extract_route_locations(prompt):

    text = prompt.lower().strip()

    if "từ" in text and "đến" in text:

        start_index = text.find("từ")
        end_index = text.find("đến")

        start_location = text[
            start_index + 2:end_index
        ].strip()

        end_location = text[
            end_index + 4:
        ].strip()

        return (
            normalize_location(start_location),
            normalize_location(end_location)
        )

    if "tới" in text:

        destination = text.split("tới")[-1].strip()

        return (
            DEFAULT_START,
            normalize_location(destination)
        )
    if "đến" in text:

        destination = text.split("đến")[-1].strip()

        return (
            DEFAULT_START,
            normalize_location(destination)
        )

    if "chỉ đường" in text:

        destination = text.split("chỉ đường")[-1].strip()

        return (
            DEFAULT_START,
            normalize_location(destination)
        )

    if "đường đi" in text:

        destination = text.split("đường đi")[-1].strip()

        return (
            DEFAULT_START,
            normalize_location(destination)
        )

    return None, None
