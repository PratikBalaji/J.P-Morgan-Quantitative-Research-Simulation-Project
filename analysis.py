import pandas as pd
import numpy as np
from datetime import datetime
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression


df = pd.read_csv('Nat_Gas.csv', parse_dates=['Dates'])
df['Ordinal_Date'] = df['Dates'].apply(lambda x: x.toordinal())


model = LinearRegression()
X = df[['Ordinal_Date']]
y = df['Prices']
model.fit(X, y)


df['Trend'] = model.predict(X)
df['Residue'] = df['Prices'] - df['Trend']
df['Month'] = df['Dates'].dt.month
monthly_seasonality = df.groupby('Month')['Residue'].mean()

def estimate_price(date_str):
    """
    Takes a date string (YYYY-MM-DD) and returns an estimated price.
    Works for both historical data and future extrapolation.
    """
    target_date = pd.to_datetime(date_str)
    ordinal_date = target_date.toordinal()
    
    
    trend_price = model.predict([[ordinal_date]])[0]
    
    
    month = target_date.month
    seasonal_adj = monthly_seasonality.get(month, 0)
    
    return trend_price + seasonal_adj


test_date = '2025-01-31'
print(f"Estimated price for {test_date}: ${estimate_price(test_date):.2f}")


future_dates = pd.date_range(start='2020-10-31', end='2025-09-30', freq='ME')
predicted_prices = [estimate_price(d) for d in future_dates]

plt.figure(figsize=(10, 6))
plt.plot(df['Dates'], df['Prices'], 'o', label='Actual Data')
plt.plot(future_dates, predicted_prices, label='Model Estimate (Trend + Seasonality)', color='red', linestyle='--')
plt.title('Natural Gas Price: Actual vs Predicted')
plt.xlabel('Date')
plt.ylabel('Price')
plt.legend()
plt.grid(True)
plt.show()