import pandas as pd

data = {
    'Total_Spent': [500, 800, 12000, 15000, 2000, 2500, 11000, 900, 3000, 13000],
    'Visits': [1, 2, 20, 25, 5, 6, 22, 1, 7, 24]
}

df = pd.DataFrame(data)
print(df)