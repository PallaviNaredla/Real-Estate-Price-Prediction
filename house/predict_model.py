import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import pickle

# Load and clean data
df = pd.read_csv('Bengaluru_House_Data.csv')
df = df.drop(['area_type', 'society', 'balcony', 'availability'], axis=1)
df = df.dropna()

df['bhk'] = df['size'].apply(lambda x: int(x.split(' ')[0]))

def convert_sqft_to_num(x):
    try:
        return float(x)
    except:
        temp = x.split('-')
        if len(temp) == 2:
            return (float(temp[0]) + float(temp[1])) / 2
        else:
            return None

df['total_sqft'] = df['total_sqft'].apply(convert_sqft_to_num)
df = df.dropna()

df = df[df['total_sqft']/df['bhk'] >= 300]

df['price_per_sqft'] = df['price']*100000 / df['total_sqft']

# One-hot encoding
location_stats = df['location'].value_counts()
df['location'] = df['location'].apply(lambda x: 'other' if location_stats[x] <= 10 else x)

dummies = pd.get_dummies(df['location'])
df = pd.concat([df, dummies.drop('other', axis=1)], axis=1)

df = df.drop(['location', 'size', 'price_per_sqft'], axis=1)

# Features and target
X = df.drop(['price'], axis=1)
y = df['price']

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
pickle.dump((model, X.columns), open('bangalore_home_prices_model.pickle', 'wb'))
