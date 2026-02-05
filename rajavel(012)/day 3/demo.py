import pandas as pd# reading the csv file
from bokeh.plotting import figure,show # showing plots
from bokeh.models import HoverTool,ColumnDataSource # interaction
data = pd.read_csv("sales_data.csv")
data["Date"] = pd.to_datetime(data["Date"],dayfirst=True)

source = ColumnDataSource(data)

p = figure(title="Monthly Sales Trends",x_axis_type="datetime",x_axis_label="Date",y_axis_label="Sales Amount",tools="pan,wheel_zoom,box_zoom,reset")
p.line(x="Date",y="Revenue",source=source,line_width=3)
p.circle(x="Date",y="Revenue",source=source,size=8)
p.add_tools(HoverTool(tooltips=[("Date","@date{%F}"),("Sales","@sales"),("Product","@Product")],formatters={"@date":"datetime"}))
show(p)
