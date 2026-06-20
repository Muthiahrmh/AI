# Import pustaka yang dibutuhkan
import pandas as pd
from sklearn.datasets import load_iris

# Load dataset Iris dari sklearn
iris = load_iris()

# Konversi ke DataFrame pandas
df = pd.DataFrame(data=iris.data, columns=iris.feature_names)

# Tambahkan kolom target (label spesies)
df['species'] = pd.Categorical.from_codes(iris.target, iris.target_names)

# Tampilkan 5 data pertama
print("Contoh data:")
print(df.head())

# Informasi umum dataset
print("\nInfo dataset:")
print(df.info())

# Statistik deskriptif
print("\nStatistik deskriptif:")
print(df.describe())