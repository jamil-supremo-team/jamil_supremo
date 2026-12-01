import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA

dataset = "Clustering.csv"
datos = pd.read_csv(dataset)

print(datos.head())

puntos = datos[["x", "y"]].copy()
print("\nValores faltantes por columna:")
print(puntos.isna().sum())

puntos = puntos.dropna(subset=["x", "y"])
print("\nFilas disponibles:", len(puntos))

valores_k = range(1, 11)
inercias = []

for k in valores_k:
    modelo = KMeans(n_clusters=k, random_state=42, n_init=10)
    modelo.fit(puntos)

    inercias.append(modelo.inertia_)
    print("K =", k, "| Inercia =", round(modelo.inertia_, 2))

plt.plot(valores_k, inercias, marker="o")
plt.xticks(valores_k)
plt.xlabel("Número de grupos (K)")
plt.ylabel("Inercia")
plt.title("Método del codo")
plt.grid()
plt.show()

for k in [2, 3, 4]:
    modelo = KMeans(n_clusters=k, random_state=42, n_init=10)
    modelo.fit(puntos)

    print("\nK =", k)
    print(pd.Series(modelo.labels_).value_counts().sort_index())

    plt.figure()
    plt.scatter(puntos["x"], puntos["y"], c=modelo.labels_)

    centros = modelo.cluster_centers_
    plt.scatter(centros[:, 0], centros[:, 1], color="red", marker="x")

    plt.xlabel("x")
    plt.ylabel("y")
    plt.title(f"K-means con K={k}")
    plt.show()

modelo_original = KMeans(n_clusters=2, random_state=42, n_init=10)
modelo_original.fit(puntos)

pca = PCA(n_components=1)
puntos_pca = pca.fit_transform(puntos)

modelo_pca = KMeans(n_clusters=2, random_state=42, n_init=10)
modelo_pca.fit(puntos_pca)

print("Porcentaje de variación conservada:",
      round(pca.explained_variance_ratio_[0] * 100, 2))

print(pd.crosstab(
    modelo_original.labels_,
    modelo_pca.labels_,
    rownames=["Grupo con x e y"],
    colnames=["Grupo con PCA"]
))
