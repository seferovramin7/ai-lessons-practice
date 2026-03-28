import pandas as pd

# Məlumatın yüklənməsi
df = pd.read_csv('customers-100.csv')




import numpy as np

# 'income' sütunu üçün Z-score hesablanması
df['income_zscore'] = (df['income'] - df['income'].mean()) / df['income'].std()

# Z-score-u 3-dən böyük və ya -3-dən kiçik olan sətirlərin filtrasiyası (Anomaliyaların silinməsi)
df_cleaned = df[(df['income_zscore'] < 3) & (df['income_zscore'] > -3)].copy()
df_cleaned = df_cleaned.drop(columns=['income_zscore'])