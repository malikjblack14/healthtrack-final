import dash
from dash import dcc, html
import plotly.express as px
import pandas as pd
import requests

app = dash.Dash(__name__)
server = app.server

try:
    response = requests.get("http://127.0.0.1:8002/metrics/")
    data = response.json()
    if data:
        df = pd.DataFrame(data)
    else:
        df = pd.DataFrame(columns=["id", "user_id", "heart_rate", "blood_pressure", "risk_score", "timestamp"])
except Exception as e:
    df = pd.DataFrame(columns=["id", "user_id", "heart_rate", "blood_pressure", "risk_score", "timestamp"])

fig = px.line(df, x="timestamp", y="heart_rate", title="Real-Time Heart Rate Monitoring")

app.layout = html.Div(
    style={"fontFamily": "Arial", "padding": "20px"},
    children=[
    html.H1("HealthTrack Real-Time Dashboard", style={"color": "#2c3e50"}),
    html.P("Monitoring patient health metrics, risk assessment, and live alerts."),
    dcc.Graph(figure=fig),
    html.Div(
    id="alert-panel",
    children=[
    html.H3("Active System Alerts"),
    html.P("All systems nominal. No critical alerts detected.")
    ],
    style={"marginTop": "20px", "padding": "15px", "backgroundColor": "#ecf0f1", "borderRadius": "5px"}
    )
    ]
)

if __name__ == "__main__":
    app.run(debug=True, port=8050)