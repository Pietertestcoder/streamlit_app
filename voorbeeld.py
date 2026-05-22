import streamlit as st
import plotly.graph_objects as go
from streamlit_plotly_events import plotly_events

LABELS = ["Jan", "Feb", "Mrt", "Apr", "May", "June"]
VALUES = [42, 57, 31, 68, 10, 14]

fig = go.Figure(go.Pie(labels = LABELS, values=VALUES))
fig.update_layout(template="plotly")

click = plotly_events(fig)

if click:
    st.write(click)
    i = click[0]["pointNumber"]
    x = LABELS[i]
    y = VALUES[i]
    st.write(f"**{x}** → {y}")
