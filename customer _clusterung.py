import pandas as pd
from sklearn.cluster import KMeans

# 1. Data
data = {
    'Total_Spent': [500, 800, 12000, 15000, 2000, 2500, 11000, 900, 3000, 13000],
    'Visits': [1, 2, 20, 25, 5, 6, 22, 1, 7, 24]
}
df = pd.DataFrame(data)

# 2. Training - KMeans, 3 Groups
model = KMeans(n_clusters=3, random_state=42, n_init=10)
df['Group'] = model.fit_predict(df[['Total_Spent', 'Visits']])

# 3. See Groups
print(df.sort_values('Group'))
print("Centers:")
print(model.cluster_centers_)