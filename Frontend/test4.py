from openai import OpenAI
import json

client = OpenAI(
    api_key="sk-qFPazA8XQvDSLx7TJux8DQ",
    base_url="https://genailab.tcs.in"
)

# Your JSON data
data = {
    "historical": {
        "2024-01": 120,
        "2024-02": 115,
        "2024-03": 130
    },
    "forecast": {
        "2024-04": 140,
        "2024-05": 150
    }
}

# Convert JSON dict to readable text for the LLM
historical_text = ", ".join([f"{k}: {v}" for k, v in data["historical"].items()])
forecast_text = ", ".join([f"{k}: {v}" for k, v in data["forecast"].items()])

prompt = f"""
Create a clean, professional line chart.

Historical data:
{historical_text}

Forecast data:
{forecast_text}

Chart requirements:
- X-axis: Dates
- Y-axis: Stock Level
- Blue solid line for historical
- Orange dashed line for forecast
- Include markers on each point
- Add title: "Stock Levels: Historical vs Forecast"
- White background
"""

# Generate image

result = client.images.generate(
    model="azure/genailab-maas-gpt-4o",
    prompt=prompt,
    size="1024x1024"
)

# Save image to a file
image_base64 = result.data[0].b64_json

import base64
with open("stock_forecast_chart.png", "wb") as f:
    f.write(base64.b64decode(image_base64))

print("Chart saved as stock_forecast_chart.png")
