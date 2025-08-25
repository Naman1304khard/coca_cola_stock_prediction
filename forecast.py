import pandas as pd 
from prophet import Prophet
from sqlalchemy import create_engine
import matplotlib.pyplot as plt

#Connect to MySQL 
engine = create_engine("mysql+mysqlconnector://root:Naman1304%40khard@localhost:3306/stock_db")

#Load data
df = pd.read_sql("SELECT Date, Close FROM  Coca_cola_stock_history", engine)

# Convert Date column safely (handles timezone offsets like -04:00)
df['Date'] = pd.to_datetime(df['Date'], errors='coerce', utc=True)
df = df.dropna(subset=['Date'])
df['Date'] = df['Date'].dt.tz_localize(None)  # remove timezone


# Prepare data for Prophet
df_prophet = df[['Date','Close']].rename(columns={'Date':'ds','Close':'y'})

#Train model
model = Prophet()
model.fit(df_prophet)

# Future prediction (next 30 days)
future = model.make_future_dataframe(periods=30)
forecast = model.predict(future)

# Save forecast to CSV
forecast[['ds','yhat']].to_csv("forecast.csv", index=False)

# Plot forecast
model.plot(forecast)
plt.title("Coca Cola Stock Price Forecast (Next 30 Days)")
plt.show()

# Component (rend, sesonality)
model.plot_components(forecast)
plt.show()