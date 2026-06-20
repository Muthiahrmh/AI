import matplotlib.pyplot as plt

# Plot sepal
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
for species in iris.target_names:
    subset = df[df['species'] == species]
    plt.scatter(subset['sepal length (cm)'], subset['sepal width (cm)'], label=species)
plt.xlabel('Sepal Length')
plt.ylabel('Sepal Width')
plt.title('Sepal Dimensions')
plt.legend()

# Plot petal
plt.subplot(1, 2, 2)
for species in iris.target_names:
    subset = df[df['species'] == species]
    plt.scatter(subset['petal length (cm)'], subset['petal width (cm)'], label=species)
plt.xlabel('Petal Length')
plt.ylabel('Petal Width')
plt.title('Petal Dimensions')
plt.legend()

plt.tight_layout()
plt.show()
