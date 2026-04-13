import matplotlib.pyplot as plt

# 1. Sales Trend
def plot_sales(df):
    plt.figure(figsize=(10,5))
    plt.plot(df['date'], df['sales'], label='Actual Sales')
    plt.title("Sales Trend")
    plt.xlabel("Date")
    plt.ylabel("Sales")
    plt.legend()
    plt.grid()
    plt.show()


# 2. Forecast vs Actual
def plot_forecast(df, forecast):
    plt.figure(figsize=(10,5))
    plt.plot(df['date'], df['sales'], label='Actual Sales')
    plt.plot(df['date'], forecast, label='Forecast', linestyle='dashed')
    plt.title("Actual vs Forecast")
    plt.xlabel("Date")
    plt.ylabel("Sales")
    plt.legend()
    plt.grid()
    plt.show()


# 3. Rolling Average Trend
def plot_rolling(df):
    plt.figure(figsize=(10,5))
    df['rolling_mean'] = df['sales'].rolling(7).mean()
    plt.plot(df['date'], df['sales'], label='Sales')
    plt.plot(df['date'], df['rolling_mean'], label='7-Day Avg', color='red')
    plt.title("Rolling Average Trend")
    plt.legend()
    plt.grid()
    plt.show()