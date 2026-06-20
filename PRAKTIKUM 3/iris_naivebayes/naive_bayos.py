import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB

# Load dataset dari CSV
iris_df = pd.read_csv('iris_naivebayes/iris_150.csv')

# Pastikan melihat nama kolom
print("Kolom CSV:", iris_df.columns)

# Konversi label species menjadi angka
iris_df['species'] = iris_df['species'].astype('category').cat.codes

X = iris_df.drop('species', axis=1)
y = iris_df['species']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.1, random_state=42)

# Model Naive Bayes
model = GaussianNB()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

# Buat hasil prediksi
hasil_prediksi = pd.DataFrame(X_test)
hasil_prediksi['Actual'] = y_test.values
hasil_prediksi['Predicted'] = y_pred
hasil_prediksi['Predicted_Label'] = hasil_prediksi['Predicted'].replace({0:'setosa', 1:'versicolor', 2:'virginica'})
hasil_prediksi['Actual_Label'] = hasil_prediksi['Actual'].replace({0:'setosa', 1:'versicolor', 2:'virginica'})

# Ubah kolom ini ke nama yang sesuai CSV-mu
kolom_fitur = list(X.columns)  # Misal: ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
print(hasil_prediksi[kolom_fitur + ['Actual_Label', 'Predicted_Label']])