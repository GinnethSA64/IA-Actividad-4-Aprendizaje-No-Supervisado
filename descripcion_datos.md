# Descripción de datos
Ginneth Sanchez — SmartRoute 3.0
Se reutilizan 600 observaciones sintéticas de [Actividad 3](https://github.com/GinnethSA64/IA-Actividad-3-Aprendizaje-Supervisado/blob/main/datos.csv), eliminando la etiqueta congestion. No son registros oficiales. Fuentes candidatas para validación futura: [Datos Abiertos Bogotá](https://datosabiertos.bogota.gov.co/) y [TransMilenio](https://www.transmilenio.gov.co/); no se han verificado conjuntos específicos.
| Variable | Descripción | Rango permitido |
|---|---|---|
| hora | Hora del día | 5–22 |
| laboral | Día laboral (1) o no laboral (0) | 0–1 |
| pasajeros | Demanda simulada | 0–150 |
| buses | Vehículos disponibles | 2–9 |
| retraso | Minutos de retraso | 0–15 |
StandardScaler transforma las cinco variables a media cero y desviación estándar uno. La variable binaria laboral puede dominar la distancia; los grupos no equivalen a niveles de congestión.
