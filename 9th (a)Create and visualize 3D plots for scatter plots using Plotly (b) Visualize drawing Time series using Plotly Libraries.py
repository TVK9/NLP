import plotly.express as px
import pandas as pd

df = pd.DataFrame({
    "x": [1, 2, 3, 4, 5],
    "y": [5, 6, 2, 7, 4],
    "z": [9, 3, 6, 1, 8]
})

fig = px.scatter_3d(df, x='x', y='y', z='z')
fig.show()

# -----

import plotly.express as px
import pandas as pd

df = pd.DataFrame({
    "date": pd.date_range(start="2024-01-01", periods=5),
    "value": [10, 15, 13, 17, 20]
})

fig = px.line(df, x='date', y='value')
fig.show()