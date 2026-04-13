from data_loader import load_data
from preprocessing import clean_data
from feature_engineering import create_features
from model import train_model
from inventory import calculate_inventory
from visualization import plot_sales, plot_forecast, plot_rolling

df = load_data("data/retail_data.csv")
df = clean_data(df)
df = create_features(df)

X = df[['lag_1', 'lag_7', 'rolling_mean']]
y = df['sales']

model = train_model(X, y)

forecast = model.predict(X)

ss, rop = calculate_inventory(forecast, std_dev=10, lead_time=7)

print("Safety Stock:", ss)
print("Reorder Point:", rop)

# Plot graphs
plot_sales(df)
plot_forecast(df, forecast)
plot_rolling(df)