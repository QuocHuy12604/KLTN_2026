import json
import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def detect_question_type(prompt):

    try:

        system_prompt = """
Bạn là bộ phân loại ý định câu hỏi.

Các nhãn hợp lệ:

route
weather
air
traffic
traffic_law
bus
parking
camera
flood
general

Chỉ trả về JSON:

{
    "intent":"..."
}

Không giải thích.
"""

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

        return result.get(
            "intent",
            "general"
        )

    except Exception:

        text = prompt.lower()

        route_keywords = [
            "chỉ đường",
            "đường đi",
            "lộ trình",
            "đi từ",
            "đi đến",
            "đi tới",
            "di chuyển",
            "từ",
            "đến",
            "tới"
        ]

        if any(
            keyword in text
            for keyword in route_keywords
        ):
            return "route"

        if "thời tiết" in text:
            return "weather"

        if "không khí" in text or "aqi" in text:
            return "air"

        if "giao thông" in text or "ùn tắc" in text:
            return "traffic"

        if "phạt" in text or "luật" in text:
            return "traffic_law"

        if "xe buýt" in text:
            return "bus"

        if "bãi đỗ" in text:
            return "parking"

        if "camera" in text:
            return "camera"

        if "ngập" in text:
            return "flood"

        return "general"


def build_system_prompt(
    current_time,
    weather_data,
    air_data,
    traffic_data,
    route_data,
    rag_context,
    advisory_data
):

    return f"""
Bạn là chatbot AI giao thông thông minh tại thành phố Huế.

THỜI GIAN:
{current_time}

THỜI TIẾT:
{weather_data}

AQI:
{air_data}

GIAO THÔNG:
{traffic_data}

TUYẾN ĐƯỜNG:
{route_data}

DỮ LIỆU RAG:
{rag_context}

CẢNH BÁO GIAO THÔNG:
{advisory_data}

QUY TẮC:
- Chỉ trả lời dựa trên dữ liệu được cung cấp.
- Không tự tạo dữ liệu.
- Không tự suy đoán.
- Nếu phần TUYẾN ĐƯỜNG có dữ liệu:
  + Bắt buộc sử dụng dữ liệu đó.
  + Không được tự tạo tên đường.
  + Không được tự tạo khoảng cách.
  + Không được tự tạo thời gian.
  + Không được suy đoán lộ trình.
- Nếu câu hỏi là chỉ đường, đường đi, lộ trình hoặc di chuyển thì ưu tiên dữ liệu TUYẾN ĐƯỜNG.
- Nếu câu hỏi là luật giao thông thì ưu tiên dữ liệu RAG.
- Trả lời ngắn gọn, rõ ràng, bằng tiếng Việt.
"""