import pandas as pd
from difflib import get_close_matches

DEFAULT_START = "77 Nguyễn Huệ Huế"

locations = pd.read_csv(
    "data/hue_locations.csv"
)

LOCATION_MAP = {
    row["name"].lower(): row["address"]
    for _, row in locations.iterrows()
}


def normalize_location(location):

    location = (
        location.lower()
        .strip()
        .replace(".", "")
        .replace(",", "")
        .replace("?", "")
        .replace("!", "")
        .replace("đh", "đại học")
    )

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

    text = (
        prompt.lower()
        .strip()
        .replace(".", "")
        .replace(",", "")
        .replace("?", "")
        .replace("!", "")
    )

    remove_words = [
        "có lưu ý gì không",
        "có gì cần lưu ý không",
        "như thế nào",
        "bao xa",
        "mất bao lâu",
        "được không",
        "giúp tôi",
        "cho tôi",
        "với",
        "hiện nay"
    ]

    if "từ" in text and "đến" in text:

        start_location = (
            text.split("từ", 1)[1]
            .split("đến", 1)[0]
            .strip()
        )

        end_location = (
            text.split("đến", 1)[1]
            .strip()
        )

        for word in remove_words:
            end_location = end_location.replace(
                word,
                ""
            )

        return (
            normalize_location(start_location),
            normalize_location(end_location.strip())
        )

    if "từ" in text and "tới" in text:

        start_location = (
            text.split("từ", 1)[1]
            .split("tới", 1)[0]
            .strip()
        )

        end_location = (
            text.split("tới", 1)[1]
            .strip()
        )

        for word in remove_words:
            end_location = end_location.replace(
                word,
                ""
            )

        return (
            normalize_location(start_location),
            normalize_location(end_location.strip())
        )
    if "chỉ đường tới" in text:

        destination = (
            text.split("chỉ đường tới", 1)[1]
            .strip()
        )

        return (
            DEFAULT_START,
            normalize_location(destination)
        )

    if "chỉ đường đến" in text:

        destination = (
            text.split("chỉ đường đến", 1)[1]
            .strip()
        )

        return (
            DEFAULT_START,
            normalize_location(destination)
        )
    if "chỉ đường" in text:

        destination = (
            text.split("chỉ đường", 1)[1]
            .strip()
        )

        return (
            DEFAULT_START,
            normalize_location(destination)
        )
    if "đường đi tới" in text:

        destination = (
            text.split("đường đi tới", 1)[1]
            .strip()
        )

        return (
            DEFAULT_START,
            normalize_location(destination)
        )
    if "đường đi đến" in text:

        destination = (
            text.split("đường đi đến", 1)[1]
            .strip()
        )

        return (
            DEFAULT_START,
            normalize_location(destination)
        )
    if "đến" in text:

        destination = (
            text.split("đến", 1)[1]
            .strip()
        )

        return (
            DEFAULT_START,
            normalize_location(destination)
        )

    if "tới" in text:

        destination = (
            text.split("tới", 1)[1]
            .strip()
        )

        return (
            DEFAULT_START,
            normalize_location(destination)
        )

    return None, None