from bokeh.plotting import figure, show
from bokeh.models import LinearColorMapper, ColorBar
from bokeh.transform import transform
from bokeh.palettes import Viridis256
from bokeh.io import output_file
import pandas as pd

output_file("heatmap.html")

data = pd.DataFrame({
    'x': [1,2,3,4,5]*5,
    'y': [1,2,3,4,5]*5,
    'value': [i*j for i in range(1,6) for j in range(1,6)]
})

mapper = LinearColorMapper(palette=Viridis256, low=min(data['value']), high=max(data['value']))

p = figure(tools="pan,wheel_zoom,box_zoom,reset", title="Heatmap")

p.rect(x="x", y="y", width=1, height=1,
       source=data,
       fill_color=transform('value', mapper),
       line_color=None)

color_bar = ColorBar(color_mapper=mapper)
p.add_layout(color_bar, 'right')

show(p)


# -----

from bokeh.plotting import figure, show
from bokeh.models import ColumnDataSource, CDSView, BooleanFilter
from bokeh.io import output_file

output_file("barchart.html")

data = {'x': ['A','B','C','D','E'], 'y': [10, 25, 15, 30, 20]}
source = ColumnDataSource(data)

filter_mask = [val > 20 for val in data['y']]
view = CDSView(filter=BooleanFilter(filter_mask))

p = figure(x_range=data['x'], tools="pan,wheel_zoom,reset", title="Filtered Bar Chart")

p.vbar(x='x', top='y', source=source, width=0.5)
p.vbar(x='x', top='y', source=source, view=view, width=0.5, color="red")

show(p)