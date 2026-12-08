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
Se incorporaron cinco capturas reales del procedimiento realizado desde el iPhone. Se presentan como registro del proceso de consulta a Copilot, uso del entorno de desarrollo y verificación del proyecto.

1. [Captura 1 — IMG_4683.png](IMG_4683.png)
2. [Captura 2 — IMG_4684.png](IMG_4684.png)
3. [Captura 3 — IMG_4685.png](IMG_4685.png)
4. [Captura 4 — IMG_4690.png](IMG_4690.png)
5. [Captura 5 — IMG_4693.png](IMG_4693.png)

[Registro oficial de ejecución exitosa en GitHub Actions](https://github.com/vitokoagrosuper-web/AI_Project/actions/runs/47983206422).

La activación estudiantil de Copilot no se ha verificado. Se abrió VS Code mediante Codespaces, pero la ejecución se realizó mediante GitHub Actions debido a las dificultades con el teclado del iPhone.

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
