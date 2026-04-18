# 📊 Google Trends vs Financial & Economic Indicators Analysis

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# =========================
# 📥 LOAD DATA
# =========================

df_tesla = pd.read_csv("tesla.csv")
df_btc_price = pd.read_csv("bitcoin_price.csv")
df_btc_search = pd.read_csv("bitcoin_search.csv")
df_unemployment = pd.read_csv("unemployment.csv")

# =========================
# 🧹 CLEANING
# =========================

df_tesla.dropna(inplace=True)
df_btc_price.dropna(inplace=True)
df_btc_search.dropna(inplace=True)
df_unemployment.dropna(inplace=True)

# Convert to datetime
df_tesla.MONTH = pd.to_datetime(df_tesla.MONTH)
df_btc_search.MONTH = pd.to_datetime(df_btc_search.MONTH)
df_unemployment.MONTH = pd.to_datetime(df_unemployment.MONTH)
df_btc_price.DATE = pd.to_datetime(df_btc_price.DATE)

# =========================
# 🔄 RESAMPLING BITCOIN
# =========================

df_btc_monthly = df_btc_price.resample('M', on='DATE').last()

# =========================
# 📊 TESLA VISUALISATION
# =========================

plt.figure(figsize=(14,8), dpi=120)
plt.title("Tesla Web Search vs Stock Price", fontsize=16)

ax1 = plt.gca()
ax2 = ax1.twinx()

ax1.set_ylabel("Tesla Price", color="red")
ax2.set_ylabel("Search Trend", color="skyblue")

ax1.plot(df_tesla.MONTH, df_tesla.TSLA_USD_CLOSE,
         color="red", linewidth=3)

ax2.plot(df_tesla.MONTH, df_tesla.TSLA_WEB_SEARCH,
         color="skyblue", linewidth=3)

plt.xticks(rotation=45)
plt.show()

# =========================
# ₿ BITCOIN VISUALISATION
# =========================

plt.figure(figsize=(14,8), dpi=120)
plt.title("Bitcoin Search vs Price", fontsize=16)

ax1 = plt.gca()
ax2 = ax1.twinx()

ax1.set_ylabel("BTC Price", color="#F08F2E")
ax2.set_ylabel("Search Trend", color="skyblue")

ax1.plot(df_btc_monthly.index, df_btc_monthly.CLOSE,
         color="#F08F2E", linestyle="--", linewidth=3)

ax2.plot(df_btc_monthly.index, df_btc_search.BTC_NEWS_SEARCH,
         color="skyblue", marker="o", linewidth=2)

plt.xticks(rotation=45)
plt.show()

# =========================
# 📉 UNEMPLOYMENT VISUALISATION
# =========================

plt.figure(figsize=(14,8), dpi=120)
plt.title('Unemployment vs Search Trends', fontsize=16)

ax1 = plt.gca()
ax2 = ax1.twinx()

ax1.set_ylabel("Unemployment Rate", color="purple")
ax2.set_ylabel("Search Trend", color="skyblue")

ax1.grid(color='grey', linestyle='--')

ax1.plot(df_unemployment.MONTH, df_unemployment.UNRATE,
         color="purple", linestyle="--", linewidth=3)

ax2.plot(df_unemployment.MONTH, df_unemployment.UE_BENEFITS_WEB_SEARCH,
         color="skyblue", linewidth=3)

plt.xticks(rotation=45)
plt.show()