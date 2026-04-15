import plotly.graph_objects as go

x = [1, 2, 3, 4, 5]
y = [2, 4, 1, 5, 3]
z = [5, 3, 6, 2, 4]

fig = go.Figure(data=go.Scatter3d(
    x=x,
    y=y,
    z=z,
    mode='lines'
))

fig.show()


# -----

import plotly.express as px
import pandas as pd

df = pd.DataFrame({
    "date": pd.date_range(start="2024-01-01", periods=6),
    "value": [12, 15, 14, 18, 17, 20]
})

fig = px.line(df, x="date", y="value")
fig.show()