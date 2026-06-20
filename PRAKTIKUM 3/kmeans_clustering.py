#pengelompokan
from sklearn.cluster import KMeans
import seaborn as sns

# Gunakan hanya 2 fitur untuk visualisasi
X_kmeans = df[['petal length (cm)', 'petal width (cm)']]

# Buat model k-means
kmeans = KMeans(n_clusters=3, random_state=42)
df['cluster'] = kmeans.fit_predict(X_kmeans)

# Visualisasi hasil clustering
sns.scatterplot(data=df, x='petal length (cm)', y='petal width (cm)', hue='cluster', palette='viridis')
plt.title("K-Means Clustering pada Petal")
plt.show()