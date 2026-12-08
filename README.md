# AI_Project — Sistema de recomendación de productos
Actividad formativa GitHub Copilot | INACAP | Unidad 3, semana 8

## Objetivo
Explorar la asistencia de inteligencia artificial en programación y aplicar aprendizaje supervisado con K vecinos más cercanos (KNN).

## Datos y metodología
Se utilizan 90 registros sintéticos, 30 por categoría (audífonos, teclado y monitor). Las tres características numéricas representan perfiles ilustrativos. La división estratificada reserva 80 % para entrenamiento y 20 % para prueba, con semilla 42. El modelo utiliza cinco vecinos. Se trata de una clasificación de categorías, no de recomendaciones personalizadas basadas en historial real.

## Desarrollo y uso de Copilot
1. Se creó el repositorio público AI_Project desde GitHub para iPhone, con README y .gitignore de Python.
2. Se publicó el código base elaborado con asistencia de ChatGPT, el CSV y las dependencias.
3. En GitHub Copilot para iPhone se solicitó analizar recommendation_system.py, explicar KNN y sugerir mejoras. Copilot explicó la carga del CSV y las características y observó que el modelo clasifica categorías sin personalización.
4. Se solicitó una versión mejorada con StandardScaler y matriz de confusión. Copilot solicitó autorización para modificar la rama principal. Su respuesta posterior indicó que no podía aplicar la actualización en ese turno, pero enumeró las mejoras. Al consultar posteriormente el repositorio se comprobó que el archivo ya contenía dichas mejoras.
5. La versión actual incorpora Pipeline con StandardScaler y KNN, comprobación de columnas, eliminación de filas incompletas, partición estratificada, exactitud y matriz de confusión. El escalador se ajusta sobre el entrenamiento para evitar filtración de datos.

## Ejecución en Visual Studio Code
Abrir la terminal integrada y ejecutar:
```bash
git clone https://github.com/vitokoagrosuper-web/AI_Project.git
cd AI_Project
python -m pip install -r requirements.txt
python recommendation_system.py
```
La exactitud en datos sintéticos no garantiza rendimiento real.

## Evidencias
Se dispone de capturas reales de la conversación de Copilot móvil: análisis del código, solicitud de autorización y recomendaciones de mejora. Queda pendiente subir las imágenes al repositorio, comprobar la activación estudiantil, realizar la práctica en VS Code y registrar la ejecución con una captura de la terminal. No se afirma que estos pasos pendientes estén realizados.

Para incorporar las capturas en una carpeta evidencias y enlazarlas desde este README, utilizar por ejemplo:
`![Ejecución](evidencias/ejecucion.png)`

Para publicar cambios locales:
```bash
git add .
git commit -m "Completar evidencias de laboratorio"
git push origin HEAD
```

## Conclusión
KNN permite ilustrar la clasificación de preferencias. La revisión con GitHub Copilot ayudó a identificar las limitaciones del sistema y mejoras de preprocesamiento y evaluación. Las sugerencias de IA deben verificarse mediante pruebas y revisión humana.

## Referencias
- https://docs.github.com/en/copilot
- https://docs.github.com/en/copilot/getting-started-with-github-copilot

## Resultados verificados en GitHub Actions
La [ejecución automática](https://github.com/vitokoagrosuper-web/AI_Project/actions/runs/47983206422) terminó correctamente. El registro del trabajo muestra exactitud de 100 % (18 de 18 ejemplos de prueba) y predicción Audifonos. Matriz de confusión:

| Real / Predicha | Audifonos | Monitor | Teclado |
|---|---:|---:|---:|
| Audifonos | 6 | 0 | 0 |
| Monitor | 0 | 6 | 0 |
| Teclado | 0 | 0 | 6 |

El estudiante abrió VS Code mediante Codespaces en iPhone, pero no logró ejecutar comandos con su teclado. Se recurrió a GitHub Actions como alternativa; no se afirma que la ejecución haya ocurrido en VS Code. El resultado corresponde exclusivamente a datos sintéticos.
