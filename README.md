# SmartRoute 3.0
## Actividad 4 - Métodos de aprendizaje no supervisado
Ginneth Sanchez | Trabajo individual

Continuación de [SmartRoute 2.0](https://github.com/GinnethSA64/IA-Actividad-3-Aprendizaje-Supervisado). K-Means sobre 600 observaciones sintéticas sin etiqueta de congestión.

## Ejecución
```bash
python -m pip install -r requirements.txt
python modelo.py
```
Se generan grupos.csv, perfiles.csv y grupos.png.

## Entregables
- [Datos](datos.csv)
- [Código Python](modelo.py)
- [Descripción](descripcion_datos.md)
- [Pruebas](pruebas.md)
- [Resultados](resultados.txt)
- [Grupos](grupos.csv)
- [Perfiles](perfiles.csv)
- [Mapa conceptual](mapa_conceptual.md)
- [Guion del video](guion_video.md)

## Resultados
k=2, silueta 0.2216; 317 registros laborales y 283 no laborales. Separación débil, dominada por la variable laboral. No representa exactitud ni validación operativa.

Referencia indicada: Palma Méndez, J. T. (2008). Inteligencia artificial: métodos, técnicas y aplicaciones. McGraw-Hill España, capítulo 16 (lectura directa pendiente).

Video pendiente de grabación y publicación.
