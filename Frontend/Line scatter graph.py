import json
import plotly.graph_objects as go

historical_json = '{"2024-01": 120, "2024-02": 115, "2024-03": 130, "2024-04": 110}'
future_json = '{"2024-05": 140, "2024-06": 150, "2024-07": 160}'

# Load JSON data
historical = json.loads(historical_json)
forecast = json.loads(future_json)

# Extract keys & values
hist_x = list(historical.keys())
hist_y = list(historical.values())

future_x = list(forecast.keys())
future_y = list(forecast.values())

# Create the figure
fig = go.Figure()

# Historical Line
fig.add_trace(go.Scatter(
    x=hist_x,
    y=hist_y,
    mode='lines+markers',
    name='Historical Data',
    line=dict(color='blue')
))

# Forecast Line (dashed)
fig.add_trace(go.Scatter(
    x=future_x,
    y=future_y,
    mode='lines+markers',
    name='LLM Forecast',
    line=dict(color='orange', dash='dash')
))

# Layout
fig.update_layout(
    title="Stock Level Forecast (Historical + LLM Prediction)",
    xaxis_title="Date",
    yaxis_title="Stock Level",
    template="plotly_white"
)

# Show chart
fig.show()
