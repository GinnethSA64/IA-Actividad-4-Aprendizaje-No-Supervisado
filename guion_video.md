# Guion de sustentación (4 minutos aproximadamente)
- 0:00–0:35. Soy Ginneth Sanchez. SmartRoute 3.0 continúa la búsqueda A* y el árbol de decisión, ahora mediante agrupamiento sin etiquetas.
- 0:35–1:15. Mostrar datos.csv: 600 situaciones simuladas, cinco variables. Se eliminó congestion de la actividad anterior. No son registros oficiales.
- 1:15–2:15. Mostrar modelo.py. StandardScaler iguala escalas; KMeans minimiza distancias cuadráticas a centroides; n_init=20 y semilla 42. Comparar k de 2 a 6 mediante silueta.
- 2:15–3:15. Ejecutar python modelo.py. Mostrar resultados.txt: k=2, silueta 0,2216; 317 y 283 registros. Los grupos corresponden a días laborales y no laborales; promedio de pasajeros 52,11 y 37,91.
- 3:15–4:00. Mostrar grupos.png y perfiles.csv. La proyección PCA representa 47,15 % de la varianza; no equivale a exactitud. La separación es débil. Con datos reales y variables adicionales podría estudiarse la planificación del servicio.