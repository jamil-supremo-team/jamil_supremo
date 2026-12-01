import pandas as pd

dataset = "estudiantes.xlsx"


estudiantes = pd.DataFrame({
    "Student Name": ["Yohel", "Alexis", "Sergio"],
    "Student Age": [20, 21, 19],
    "No. of Lab completed.": [8, 7, 9],
    "Average score": [85, 78, 92]
})

estudiantes.to_excel(dataset, index=False)


def leer(archivo):
    return pd.read_excel(archivo)

def convertir(tabla):
    return tabla.to_string(index=False)


datos_leidos = leer(dataset)
print(convertir(datos_leidos))
