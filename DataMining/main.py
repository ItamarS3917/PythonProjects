import pandas as pd
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv('csvTemp_copy.csv')

print(type(df))
data_list = df.to_list()