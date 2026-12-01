
LABORATORIO 10 - SISTEMAS EMBEBIDOS II
Redes neuronales, clustering y aprendizaje automático

1. DESCRIPCIÓN DEL REPOSITORIO

Este repositorio contiene los códigos desarrollados durante el Laboratorio 10 de Sistemas Embebidos II. Los programas fueron realizados inicialmente en Google Colab y posteriormente organizados en archivos Python (.py) independientes para facilitar su ejecución en Visual Studio Code.

Se utilizan herramientas de aprendizaje supervisado y no supervisado, procesamiento de datos, redes neuronales artificiales y redes neuronales convolucionales (CNN) para el reconocimiento de dígitos. También se implementa una comunicación UART entre Raspberry Pi y Tiva C para controlar un LED y un motor DC a partir de los dígitos del ejercicio 8.

2. REQUISITOS Y PROCEDIMIENTO DE EJECUCIÓN

- Tener Python 3 instalado en una versión compatible con TensorFlow.
- Descargar los archivos del repositorio y colocarlos en una misma carpeta.
- Abrir la carpeta desde Visual Studio Code y seleccionar el intérprete de Python correspondiente.
- Instalar las librerías indicadas en requirements_lab10.txt mediante el comando:

  python -m pip install -r requirements_lab10.txt

  En Ubuntu también se puede utilizar python3 en lugar de python. Se recomienda utilizar un entorno virtual.

- Colocar el archivo Clustering.csv en la carpeta de trabajo para ejecutar el ejercicio 6.
- Abrir el archivo .py del ejercicio deseado y ejecutarlo mediante la opción Run Python File de Visual Studio Code, desde la carpeta del repositorio.
- Los ejercicios 7 y 8 utilizan el dataset MNIST, que se descarga automáticamente la primera vez que se utiliza.
- Ejecutar el ejercicio 7 antes del ejercicio 8 si todavía no se dispone del modelo entrenado modelo_cnn_mnist.keras.
- Los resultados se muestran en la consola y, cuando corresponde, mediante gráficos de Matplotlib. Cerrar cada ventana gráfica para continuar con la ejecución si el programa queda esperando.

- Para el ejercicio 9, instalar PySerial en la Raspberry Pi (python3 -m pip install pyserial, dentro del entorno virtual si corresponde), y compilar y cargar ejercicio_9.c en la Tiva C mediante un proyecto configurado con TivaWare.

3. EJERCICIOS Y FUNCIONALIDAD

EJERCICIO 1 - Red neuronal simple
Archivo: ejercicio_1.py

Se implementa una red neuronal de una sola neurona para aprender la relación entre los datos de entrada y salida correspondientes a la función y = 3x + 2.

Procedimiento:
- Definir los datos de entrenamiento mediante NumPy.
- Construir un modelo secuencial con una capa Dense de una neurona.
- Compilar el modelo utilizando Adam con una tasa de aprendizaje de 0.02 y el error cuadrático medio (MSE).
- Entrenar durante 500 épocas, evaluar la pérdida y realizar predicciones.

El programa muestra las predicciones de los datos de entrenamiento y de las entradas x = 5 y x = 3.3, cuyos resultados esperados son aproximadamente 17 y 11.9.

EJERCICIO 2 - Comparación de arquitecturas de redes neuronales
Archivo: ejercicio_2.py

Se analiza cómo la cantidad de neuronas y la función de activación influyen en las predicciones de una red neuronal.

Procedimiento:
- Utilizar los mismos datos del ejercicio 1.
- Crear tres modelos: uno con 3 neuronas ocultas, otro con 5 neuronas ocultas y otro con 5 neuronas ocultas y activación ReLU.
- Entrenar cada modelo durante 2000 épocas utilizando Adam y MSE.
- Comparar las predicciones para x = 5 y x = 3.3.

El programa permite observar las diferencias entre las tres arquitecturas, especialmente al predecir valores fuera del rango de entrenamiento.

EJERCICIO 3 - Creación y lectura de un archivo Excel
Archivo: ejercicio_3.py

Se utiliza Pandas para almacenar y recuperar información de estudiantes, incluyendo nombres, edades, laboratorios completados y calificaciones promedio.

Procedimiento:
- Crear un DataFrame con los datos de tres estudiantes.
- Guardar la información en estudiantes.xlsx.
- Leer el archivo mediante una función y convertir la tabla a texto sin índices.
- Mostrar los datos en la consola.

El archivo estudiantes.xlsx se genera automáticamente durante la ejecución.

EJERCICIO 4 - Fundamentos de clustering

Corresponde al contenido teórico sobre clustering, clasificación, K-means y K-means++. No se incluye un archivo Python independiente para este bloque teórico.

EJERCICIO 5 - Agrupamiento de clientes mediante K-means
Archivo: ejercicio_5.py

Se aplica aprendizaje no supervisado para agrupar 15 clientes según su saldo y cantidad de transacciones.

Procedimiento:
- Crear el conjunto de datos de clientes.
- Aplicar K-means con 4 grupos a los datos originales.
- Escalar los datos mediante MinMaxScaler y repetir el agrupamiento.
- Mostrar los grupos, sus promedios y un gráfico con los centroides.
- Comparar los resultados para K = 4, 5 y 6 utilizando la inercia y la cantidad de clientes por grupo.

El programa permite observar el efecto del escalado y del número de grupos en el clustering. Se conserva el título original del gráfico, que indica K=5 aunque el gráfico corresponde a K=4.

EJERCICIO 6 - Método del codo, K-means y PCA
Archivo: ejercicio_6.py
Archivo requerido: Clustering.csv

Se analiza un conjunto de datos mediante técnicas de agrupamiento y reducción de dimensionalidad.

Procedimiento:
- Cargar el archivo CSV, seleccionar las columnas x e y y eliminar filas con valores faltantes en dichas columnas.
- Calcular la inercia para valores de K entre 1 y 10 y representar el método del codo.
- Realizar y graficar agrupamientos con K = 2, 3 y 4.
- Aplicar PCA para reducir los datos de dos dimensiones a una.
- Comparar el agrupamiento con K = 2 antes y después de aplicar PCA mediante una tabla cruzada.

El programa permite identificar una cantidad apropiada de grupos y evaluar cuánta variación de los datos se conserva al reducir su dimensionalidad.

EJERCICIO 7 - Entrenamiento de una CNN con MNIST
Archivo: ejercicio_7.py

Se construye una red neuronal convolucional para clasificar imágenes de dígitos manuscritos del 0 al 9.

Procedimiento:
- Cargar MNIST, con 60 000 imágenes de entrenamiento y 10 000 de prueba.
- Redimensionar las imágenes a 28 x 28 x 1, normalizar los píxeles y convertir las etiquetas a formato one-hot.
- Construir una CNN con capas convolucionales de 32 y 64 filtros, MaxPooling, Flatten, una capa Dense de 128 neuronas y una salida de 10 neuronas con Softmax.
- Entrenar durante 5 épocas, con lotes de 128 muestras y un 10 % de validación.
- Evaluar la precisión con los datos de prueba y guardar el modelo entrenado.

El programa genera modelo_cnn_mnist.keras, que se utiliza posteriormente en el ejercicio 8.

EJERCICIO 8 - Reconocimiento de dígitos manuscritos
Archivo: ejercicio_8.py
Archivo requerido: modelo_cnn_mnist.keras

Se utiliza la CNN entrenada en el ejercicio 7 para reconocer tres imágenes del conjunto de prueba de MNIST.

Procedimiento:
- Cargar el dataset MNIST y el modelo entrenado.
- Seleccionar las imágenes con índices 1, 12 y 200, correspondientes a los dígitos 2, 9 y 3.
- Normalizar y redimensionar cada imagen antes de realizar la predicción.
- Obtener el dígito predicho y su porcentaje de confianza.
- Mostrar las tres imágenes junto con sus valores reales y predichos.

El programa permite comprobar visualmente el funcionamiento del modelo de clasificación sin volver a entrenarlo.

EJERCICIO 9 - Comunicación UART y control de actuadores
Archivos: ejercicio_9.py (Raspberry Pi) y ejercicio_9.c (Tiva C)

Se implementa la comunicación serial entre la Raspberry Pi y la Tiva C para controlar un LED y el sentido de giro de un motor DC según los dígitos correspondientes al ejercicio 8.

Procedimiento:
- Compilar y cargar el código C en la Tiva C utilizando TivaWare.
- Conectar el LED (PN0) y las entradas de un driver de motor a PF0 y PF1. No conectar el motor directamente a los GPIO. Utilizar alimentación adecuada para el motor y tierra común con el driver.
- Conectar la Raspberry Pi y la Tiva C mediante una interfaz serial compatible con UART0. Si se utiliza UART directa, conectar TX con RX y compartir GND, con niveles lógicos de 3.3 V. UART0 utiliza PA0 (RX) y PA1 (TX).
- Ejecutar ejercicio_9.py en la Raspberry Pi. El programa busca el primer puerto existente entre /dev/ttyACM0, /dev/serial0, /dev/ttyUSB0 y /dev/ttyAMA0. Verificar que corresponda a la conexión utilizada y que se tengan permisos de acceso.
- Establecer la comunicación a 115200 baudios, 8 bits, sin paridad y un bit de parada (8N1).
- Enviar automáticamente los dígitos 2, 9 y 3 mediante mensajes PRED:<digito> terminados en un salto de línea, con una espera de 4 segundos después de cada envío.
- La Tiva C recibe los caracteres, reconstruye cada mensaje y actualiza las salidas GPIO del LED y del motor.
- Después de la secuencia automática, introducir dígitos manualmente desde la consola. Al escribir salir, exit o q, se envía el dígito 3 antes de cerrar la comunicación.

Acciones implementadas:
- Dígito 2: LED encendido y motor hacia adelante (PF0=1, PF1=0).
- Dígito 9: LED parpadeante y motor en reversa (PF0=0, PF1=1).
- Dígito 3 u otro valor numérico: LED apagado y motor detenido (PF0=0, PF1=0).

El programa C configura el reloj a 120 MHz y recibe los mensajes mediante consulta continua de UART0, sin utilizar interrupciones para la recepción. El parpadeo se genera mediante un contador de ciclos del bucle principal, no mediante un temporizador de periodo fijo.

El código Python utiliza los tres dígitos esperados del ejercicio 8, definidos directamente en una lista. No ejecuta nuevamente la CNN ni carga el archivo .keras. Por ello, el ejercicio 9 demuestra la comunicación y el control físico con dichos valores, sin inferencia automática en tiempo real.

4. ARCHIVOS COMPLEMENTARIOS

- requirements_lab10.txt: lista de librerías necesarias para los ejercicios anteriores.
- PySerial: dependencia adicional de ejercicio_9.py.
- TivaWare: biblioteca requerida para compilar ejercicio_9.c.
- Clustering.csv: conjunto de datos externo utilizado en el ejercicio 6.
- estudiantes.xlsx: archivo generado por el ejercicio 3.
- modelo_cnn_mnist.keras: modelo generado por el ejercicio 7 y requerido por el ejercicio 8.

Los ejercicios son independientes en cuanto a sus importaciones y variables. Los archivos externos mencionados deben estar disponibles cuando corresponda. Los resultados del entrenamiento pueden variar entre ejecuciones.
