# FinancialVizDashboard

This project was created while I was completing my master's degree. It is a dashboard for stock data, making it easy to see patterns and trends within the stocks selected. 

## Architecture

This project uses Python for the server-side operations and the data wrangling. It uses D3.js to generate the visualizations and user interaction. HTML / CSS is used for the web application presentation. It consists of the following features:
- The python package ```yfinance``` is used to collect recent stock data on 24 different stocks
- The data is then sent through an ETL pipeline to clean and transform the data to make the visualizations from it
- The data is then used to make the visualizations and is then presented on the dashboard

## Installation

To install the needed packages, install the ```requirements.txt``` file as shown below:

```pip install -r requirements.txt```

## Running the Application

Run the application by running:
```python server.py```

Then click the link it presents to get taken to the dashboard.
