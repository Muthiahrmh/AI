#menampilkan informasi dasar
from sklearn.datasets import load_iris
import pandas as pd

# Load dataset
iris = load_iris()

# Konversi ke DataFrame
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['target'] = iris.target
df['species'] = pd.Categorical.from_codes(iris.target, iris.target_names)

# Tampilkan 5 data pertama
print(df.head())
