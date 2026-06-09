import os
import streamlit as st

from openai import OpenAI
from dotenv import load_dotenv
from datetime import datetime

from api.ThoiTiet import get_hue_weather
from api.KhongKhi import get_hue_air_quality
from api.GiaoThong import get_traffic_flow

from database.db import (
    init_db,
    create_default_user,
    save_chat_history,
    save_api_log,
    get_recent_chats,
    get_recent_api_logs,
    get_all_chat_history,
)

from rag.rag_engine import build_rag_context

from services.chat_service import (
    detect_question_type,
    build_system_prompt
)
from services.advisory_service import (
     build_advisory
)
from services.route_analyzer import (
    analyze_route
)
from services.route_service import get_route_from_prompt

from utils.csv_loader import read_all_csv
from utils.txt_loader import read_all_txt

st.set_page_config(
    page_title="Hue Traffic AI",
    page_icon="🚦",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

st.markdown('''
<style>
.stApp {
    background: #f8fbff;
    color: #102a5c;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #f4f8ff, #ffffff);
    border-right: 1px solid #e2e8f0;
}
.block-container {
    padding-top: 1.5rem;
    max-width: 1350px;
}

.hero {
    background: linear-gradient(120deg, #ffffff 0%, #eef6ff 65%, #dbeafe 100%);
    border: 1px solid #dbeafe;
    border-radius: 22px;
    padding: 34px 42px;
    margin-bottom: 26px;
    box-shadow: 0 8px 26px rgba(37, 99, 235, 0.08);
}

.hero h1 {
    color: #123c91 !important;
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 10px;
}

.hero p {
    color: #334155 !important;
    font-size: 17px;
    font-weight: 500;
}

.sidebar-title {
    color: #123c91;
    font-size: 22px;
    font-weight: 800;
    margin-bottom: 3px;
}

.sidebar-sub {
    color: #64748b;
    font-size: 13px;
    margin-bottom: 28px;
}

.section-title {
    color: #1e3a8a;
    font-size: 14px;
    font-weight: 800;
    margin-top: 20px;
    margin-bottom: 10px;
    text-transform: uppercase;
}

.status-card {
    background: #ffffff;
    color: #1e293b;
    padding: 12px 14px;
    border-radius: 12px;
    border: 1px solid #dbeafe;
    margin-bottom: 8px;
    font-size: 14px;
    font-weight: 650;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);

    min-height: 48px;
    display: flex;
    align-items: center;

    overflow: visible !important;
    white-space: normal !important;
    word-break: break-word !important;
}

.chat-card-user {
    background: #eef5ff;
    border: 1px solid #bfdbfe;
    padding: 17px 20px;
    border-radius: 15px;
    margin-bottom: 14px;
    color: #1e3a8a;
    font-weight: 600;
    box-shadow: 0 3px 10px rgba(37, 99, 235, 0.04);
}

.chat-card-bot {
    background: #ffffff;
    border: 1px solid #dbeafe;
    padding: 18px 22px;
    border-radius: 16px;
    margin-bottom: 18px;
    color: #0f172a;
    box-shadow: 0 5px 18px rgba(15, 23, 42, 0.05);
}

.chat-role {
    font-weight: 800;
    margin-bottom: 8px;
    color: #2563eb;
}

.chat-role-bot {
    font-weight: 800;
    margin-bottom: 8px;
    color: #16a34a;
}

.history-item {
    background: #ffffff;
    border: 1px solid #dbeafe;
    padding: 9px 11px;
    border-radius: 10px;
    margin-bottom: 7px;
    font-size: 13px;
    color: #1e293b;
    box-shadow: 0 2px 7px rgba(15, 23, 42, 0.03);
}

.api-log {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    padding: 8px 10px;
    border-radius: 9px;
    margin-bottom: 6px;
    font-size: 12px;
    color: #334155;
}

.badge-success {
    background: #dcfce7;
    color: #15803d;
    padding: 2px 8px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 700;
    float: right;
}

.badge-error {
    background: #fee2e2;
    color: #b91c1c;
    padding: 2px 8px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 700;
    float: right;
}

.stChatInputContainer {
    background: #f8fbff;
}

.stChatInputContainer > div {
    background: #ffffff !important;
    border: 1px solid #bfdbfe !important;
    border-radius: 20px !important;
    box-shadow: 0 6px 20px rgba(37, 99, 235, 0.08);
}

textarea {
    color: #0f172a !important;
}

h1, h2, h3, h4, h5, h6, p, span, label, div {
    font-family: "Segoe UI", sans-serif;
}

hr {
    border-color: #e2e8f0;
}
</style>
''', unsafe_allow_html=True)

init_db()

USER_ID = create_default_user()

@st.cache_data
def load_csv_data():
    return read_all_csv()

@st.cache_data
def load_txt_data():
    return read_all_txt()


try:
    csv_data = str(load_csv_data())
except Exception as e:
    csv_data = f"Lỗi CSV: {e}"

try:
    txt_data = str(load_txt_data())
except Exception as e:
    txt_data = f"Lỗi TXT: {e}"

def get_current_time():
    return datetime.now().strftime("%H:%M:%S ngày %d/%m/%Y")

with st.sidebar:
    st.markdown('''
    <div style="display:flex; gap:10px; align-items:center; margin-bottom:25px;">
        <div style="font-size:34px;">🚦</div>
        <div>
            <div class="sidebar-title">Hue Traffic AI</div>
            <div class="sidebar-sub">Giao thông thông minh</div>
        </div>
    </div>
    ''', unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Trạng thái hệ thống</div>',
        unsafe_allow_html=True
    )

    services = [
        "OpenAI GPT-4o-mini",
        "OpenRouteService API",
        "API thời tiết",
        "API không khí",
        "API giao thông",
        "RAG TXT / CSV",
        "SQLite Database"
    ]

    for service in services:
        st.markdown(
            f'<div class="status-card">✅ {service}</div>',
            unsafe_allow_html=True
        )

    st.markdown(
        '<div class="section-title">Lịch sử hội thoại</div>',
        unsafe_allow_html=True
    )

    recent_chats = get_recent_chats()

    if recent_chats:
        for q, q_type, created_at in recent_chats:
            short_q = q[:32] + "..." if len(q) > 32 else q

            st.markdown(
                f'''
                <div class="history-item">
                    💬 {short_q}
                    <span style="float:right; color:#2563eb;">{q_type}</span>
                </div>
                ''',
                unsafe_allow_html=True
            )
    else:
        st.info("Chưa có lịch sử hội thoại.")

    st.markdown(
        '<div class="section-title">Nhật ký API mới nhất</div>',
        unsafe_allow_html=True
    )

    recent_logs = get_recent_api_logs()

    if recent_logs:
        for api_name, status, created_at in recent_logs:
            badge_class = "badge-success" if status == "success" else "badge-error"

            st.markdown(
                f'''
                <div class="api-log">
                    {api_name}
                    <span class="{badge_class}">{status}</span>
                </div>
                ''',
                unsafe_allow_html=True
            )
    else:
        st.info("Chưa có nhật ký API.")

    st.markdown("<hr>", unsafe_allow_html=True)
    st.caption("© 2026 Hue Traffic AI")
    
    show_history = st.checkbox(
    "📚 Xem toàn bộ lịch sử chat"
)
    if st.button("🗑️ Cuộc trò chuyện mới", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

st.markdown('''
<div class="hero">
    <h1>🚦 Chatbot Giao Thông Thông Minh Huế</h1>
    <p>Ứng dụng AI hỗ trợ tra cứu giao thông, thời tiết, tuyến đường và luật giao thông tại Huế.</p>
</div>
''', unsafe_allow_html=True)

if show_history:

    st.subheader("📚 Toàn bộ lịch sử hội thoại")

    chats = get_all_chat_history()

    if chats:

        for chat in chats:

            history_id = chat[0]
            question = chat[1]
            answer = chat[2]
            question_type = chat[3]
            created_at = chat[4]

            with st.expander(
                f"#{history_id} | {created_at}"
            ):

                st.markdown(
                    f"**Loại:** {question_type}"
                )

                st.markdown(
                    f"**Câu hỏi:** {question}"
                )

                st.markdown(
                    "**Trả lời:**"
                )

                st.write(answer)

    else:
        st.info("Chưa có dữ liệu.")
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(
            f'''
            <div class="chat-card-user">
                <div class="chat-role">👤 Người dùng</div>
                {msg["content"]}
            </div>
            ''',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f'''
            <div class="chat-card-bot">
                <div class="chat-role-bot">🤖 Chatbot AI</div>
                {msg["content"]}
            ''',
            unsafe_allow_html=True
        )

prompt = st.chat_input("Nhập câu hỏi giao thông...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })
    question_type = detect_question_type(prompt)

    api_status = []

    try:
        weather_data = get_hue_weather()
        api_status.append(("Weather API", "success"))
    except Exception as e:
        weather_data = f"Lỗi thời tiết: {e}"
        api_status.append(("Weather API", "error"))

    try:
        air_data = get_hue_air_quality()
        api_status.append(("Air Quality API", "success"))
    except Exception as e:
        air_data = f"Lỗi AQI: {e}"
        api_status.append(("Air Quality API", "error"))

    try:
        traffic_data = get_traffic_flow()
        advisory_data = build_advisory(
            weather_data,
            air_data,
            traffic_data
)
        api_status.append(("Traffic API", "success"))
    except Exception as e:
        traffic_data = f"Lỗi giao thông: {e}"
        api_status.append(("Traffic API", "error"))

    route_data = ""

    if question_type == "route":
        try:
            route_data = get_route_from_prompt(prompt)
            route_warning = analyze_route(
            route_data
)
            api_status.append(("OpenRouteService API", "success"))
        except Exception as e:
            route_data = f"Lỗi OpenRouteService API: {e}"
            api_status.append(("OpenRouteService API", "error"))

    rag_context = build_rag_context(
        prompt,
        txt_data,
        csv_data
    )

    current_time = get_current_time()

    system_prompt = build_system_prompt(
    current_time,
    weather_data,
    air_data,
    traffic_data,
    route_data,
    rag_context,
    advisory_data
)

    with st.spinner("AI đang phân tích dữ liệu..."):

        try:

            if question_type == "route":

                route_context = f"""
                    Tuyến đường:
                    {route_data}

                    Thông tin cảnh báo:
                    {route_warning}

                    Điều kiện hiện tại:
                    {advisory_data}
                    """

                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                            {
                                                    "role": "system",
                                                    "content": """
                            Bạn là chuyên gia giao thông Huế.

                            Hãy phân tích tuyến đường được cung cấp.

                            Không thay đổi khoảng cách.
                            Không thay đổi thời gian.
                            Không tự tạo tuyến đường mới.

                            Chỉ đưa ra:
                            - Các lưu ý giao thông
                            - Điểm ùn tắc
                            - Điểm ngập
                            - Camera giao thông
                            - Khuyến nghị di chuyển
                            """
                        },
                        {
                            "role": "user",
                            "content": route_context
                        }
                    ]
                )

                reply = (
                            route_data
                            + "\n\n"
                            + response.choices[0].message.content
                        )

            else:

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
                    ]
                )

                reply = response.choices[0].message.content
        except Exception as e:
                reply = f"Lỗi OpenAI API: {e}"

        history_id = save_chat_history(
                USER_ID,
                prompt,
                reply,
                question_type
            )

        for api_name, status in api_status:
                save_api_log(
                    history_id,
                    api_name,
                    prompt,
                    status
                )

        st.session_state.messages.append({
                "role": "assistant",
                "content": reply
            })

        st.rerun()