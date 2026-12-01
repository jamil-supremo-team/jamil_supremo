import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
from sklearn.cluster import KMeans


clients = pd.DataFrame({
    "saldo": [750, 1245, 230, 533, 490, 1000, 190, 900, 600, 50, 1100, 930, 450, 330, 750],
    "transacciones": [3, 1, 4, 3, 2, 1, 0, 3, 2, 1, 0, 4, 3, 2, 0]
})

print(clients)

kmeans_o = KMeans(n_clusters=4, random_state=42, n_init=10)
kmeans_o.fit(clients.values)

resultado_original = clients.copy()
resultado_original["cluster"] = kmeans_o.labels_

print(resultado_original)

scaler = MinMaxScaler().fit(clients.values)
clients_escalados = pd.DataFrame(
    scaler.transform(clients.values),
    columns=["saldo", "transacciones"]

)

kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
kmeans.fit(clients_escalados.values)

resultado = clients.copy()
resultado["cluster"] = kmeans.labels_

print(resultado)
print("\nPromedios por grupo en las unidades originales:")
print(resultado.groupby("cluster").mean().round(2))

plt.scatter(
    clients_escalados["saldo"],
    clients_escalados["transacciones"],
    c=kmeans.labels_,
    marker="x"
)

centros = kmeans.cluster_centers_
plt.scatter(centros[:, 0], centros[:, 1], color="red", marker="o",
            label="Centroides")

plt.xlabel("Gasto promedio escalado")
plt.ylabel("Compras con tarjeta escaladas")
plt.title("Clientes de la veterinaria - K=5")
plt.legend()
plt.show()

for k in [4, 5, 6]:
    modelo = KMeans(n_clusters=k, random_state=42, n_init=10)
    modelo.fit(clients_escalados.values)

    comparacion = clients.copy()
    comparacion["cluster"] = modelo.labels_

    print("\nK =", k)
    print("Inercia =", round(modelo.inertia_, 4))
    print(comparacion.groupby("cluster").mean().round(2))
    print("Clientes por grupo:")
    print(comparacion.groupby("cluster").size())
