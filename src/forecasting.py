import pandas as pd
from prophet import Prophet


def forecast_revenue(df):
    daily_revenue = df.groupby('date')['revenue'].sum().reset_index()
    daily_revenue.columns = ['ds', 'y']

    model = Prophet()
    model.fit(daily_revenue)

    future = model.make_future_dataframe(periods=30)
    forecast = model.predict(future)

    return forecast[['ds', 'yhat']]