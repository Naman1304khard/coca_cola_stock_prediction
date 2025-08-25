import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine

# Connect to MySQL 
engine = create_engine("mysql+mysqlconnector://root:Naman1304%40khard@localhost:3306/stock_db")

# Load data 
df = pd.read_sql("Select * FROM Coca_cola_stock_history", engine)

# Convert date column
df['Date'] = pd.to_datetime(df['Date'],errors='coerce',utc=True)

#Droping rows with missing dates
df= df.dropna(subset=['Date'])

#Removing timezone (make them naive)
df['Date']= df['Date'].dt.tz_localize(None)

#Plot Closing Price Trend
plt.figure(figsize=(12,6))
plt.plot(df['Date'], df['Close'], label="Closing Price", color='blue')
plt.title("Coca Cola Stock Closing Price Trend")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.show()

#MoVING  Average (50 & 200 days)
df['MA50'] = df['Close'].rolling(50).mean()
df['MA200'] = df['Close'].rolling(200).mean()

plt.figure(figsize=(12,6))
plt.plot(df['Date'],df['Close'], label="Closing Price",alpha=0.6)
plt.plot(df['Date'], df['MA50'], label="50-day MA", color= 'orange')
plt.plot(df['Date'], df["MA200"], label= "200-day MA", color='red')
plt.legend()
plt.title("Coca Cola Stock with Moving Average")
plt.show()

# Daily Return Distribution 
df['Daily_Return'] = df['Close'].pct_change()
sns.histplot(df['Daily_Return'].dropna(), bins=50,kde=True,color='purple')
plt.title('Daily Returns Distribution')
plt.show()