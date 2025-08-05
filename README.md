# 🤖 Weather Agent

A simple, theme-aware weather application built with Python and Streamlit. This app uses a basic "Agent-Tool" pattern to fetch real-time weather data from WeatherAPI.com.

!

## ✨ Features

-   **City Selection**: Choose from a predefined list of major cities.
-   **Real-Time Data**: Get current temperature, humidity, and weather conditions.
-   **Dynamic Dark Theme**: The UI background and colors change dynamically based on the current weather (e.g., a blue gradient for rain, an orange one for sun).
-   **Agent-Based Design**: Uses a simple agent to wrap the weather-fetching tool, making the code modular and scalable.

## 🚀 How to Run Locally

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/shettysushanth933/weather-agent](https://github.com/shettysushanth933/weather-agent.git)
    cd YOUR_REPO_NAME
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv .venv
    # On Windows
    .\.venv\Scripts\activate
    # On macOS/Linux
    source .venv/bin/activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up your API Key:**
    -   Create a folder named `.streamlit`.
    -   Inside it, create a file named `secrets.toml`.
    -   Add your API key to the file like this:
        ```toml
        WEATHER_API_KEY = "your_actual_api_key_here"
        ```

5.  **Run the Streamlit app:**
    ```bash
    streamlit run app.py
    ```
