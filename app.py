# app.py

import streamlit as st
from weather_collector import root_agent

# --- Page Configuration ---
st.set_page_config(
    page_title="Weather Agent",
    page_icon="🤖",
    layout="centered"
)

# --- Theme & CSS Function (Dark Mode Only) ---
def get_dark_theme_css(condition: str):
    """
    Returns a custom CSS style for a dark theme based on the weather condition.
    """
    condition = condition.lower()

    # [background_css, text_color, secondary_bg, page_icon]
    palettes = {
        "initial": [
            "linear-gradient(to top, #0f2027, #203a43, #2c5364)", 
            "#ffffff", 
            "rgba(255, 255, 255, 0.1)", 
            "👋"
        ],
        "sunny": [
            "linear-gradient(to top, #3a240d 0%, #4c6878 100%)", 
            "#ffffff", 
            "rgba(38, 155, 255, 0.25)", 
            "☀️"
        ],
        "cloudy": [
            "linear-gradient(to top, #304352 0%, #d7d2cc 100%)", 
            "#ffffff", 
            "rgba(200, 200, 200, 0.2)", 
            "☁️"
        ],
        "rainy": [
            "linear-gradient(to top, #2c3e50 0%, #4ca1af 100%)", 
            "#ffffff", 
            "rgba(70, 130, 180, 0.25)", 
            "🌧️"
        ],
        "snowy": [
            "linear-gradient(120deg, #3a6087 0%, #4a82a8 100%)", 
            "#ffffff", 
            "rgba(135, 206, 250, 0.25)", 
            "❄️"
        ],
        "stormy": [
            "linear-gradient(to top, #30cfd0 0%, #330867 100%)", 
            "#ffffff", 
            "rgba(255, 255, 255, 0.2)", 
            "⛈️"
        ],
        "default": [
            "linear-gradient(to top, #0f2027, #203a43, #2c5364)", 
            "#ffffff", 
            "rgba(110, 110, 110, 0.25)", 
            "🌫️"
        ]
    }

    # Determine which weather palette to use
    weather_key = "default"
    if condition == "initial": weather_key = "initial"
    elif "sun" in condition or "clear" in condition: weather_key = "sunny"
    elif "cloud" in condition or "overcast" in condition: weather_key = "cloudy"
    elif "rain" in condition or "drizzle" in condition: weather_key = "rainy"
    elif "snow" in condition or "ice" in condition or "blizzard" in condition: weather_key = "snowy"
    elif "thunder" in condition: weather_key = "stormy"

    bg_css, text_color, secondary_bg, page_icon = palettes[weather_key]

    # Apply the CSS
    st.markdown(f"""
        <style>
        .stApp {{
            background: {bg_css};
            color: {text_color};
        }}
        .stMetric, .stMarkdown, .stAlert, .stSelectbox label, .stButton button {{
            color: {text_color} !important;
        }}
        .stAlert, .stSuccess {{
            background-color: {secondary_bg};
        }}
        .stButton button {{
            border: 2px solid {text_color};
            background-color: transparent; border-radius: 0.5rem;
        }}
        .stButton button:hover {{
            border-color: #ff4b4b; color: #ff4b4b !important;
        }}
        </style>
        """, unsafe_allow_html=True)
    return page_icon

# --- Initialize State & Session Data ---
if "weather_data" not in st.session_state:
    st.session_state.weather_data = None

# --- UI Rendering Logic ---
if st.session_state.weather_data and "error" not in st.session_state.weather_data:
    # --- AFTER a successful search: Show weather data and theme ---
    data = st.session_state.weather_data
    page_icon = get_dark_theme_css(data['condition'])
    st.title(f"{page_icon} Weather Agent")
else:
    # --- BEFORE a search: Show the initial landing page UI ---
    page_icon = get_dark_theme_css("initial")
    st.title(f"{page_icon} Weather Agent")
    st.markdown("### Welcome! Select a city to get real-time weather data.")
    if st.session_state.weather_data and "error" in st.session_state.weather_data:
        st.error(f"**Error:** {st.session_state.weather_data['error']}")


# --- Input Controls ---
cities = [
    "Thane", "Mumbai", "Delhi", "Bengaluru", "London", "New York", "Tokyo",
    "Paris", "Sydney", "Dubai", "Moscow", "Singapore"
]
selected_city = st.selectbox(
    "Select a City",
    options=cities,
    index=0 # Default to Thane
)

if st.button(f"Find Weather for {selected_city}"):
    with st.spinner("Asking the agent for weather data..."):
        st.session_state.weather_data = root_agent.get_weather(selected_city)
    st.rerun()

# --- Display Results (if they exist) ---
if st.session_state.weather_data and "error" not in st.session_state.weather_data:
    data = st.session_state.weather_data
    st.success(f"Current weather in **{data['city']}, {data['country']}**")
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="🌡️ Temperature", value=f"{data['temp_c']} °C")
    with col2:
        st.metric(label="💧 Humidity", value=f"{data['humidity']}%")
    st.info(f"**Condition:** {data['condition']}", icon="ℹ️")
    with st.expander("See full JSON data from the agent"):
        st.json(data)

# --- Explanation Section ---
with st.expander("What is the 'Agent' doing in this project?"):
    st.markdown("""
        In this project, the **Agent** (`WeatherAgent` class) acts as a specialized worker responsible for a specific task: fetching weather data. It's a design pattern that separates the *ability* to do something (the "tool") from the *entity* that does it (the "agent"). This makes the code more organized and scalable, especially if you were to add more tools like getting a forecast or air quality data.
    """)