# AI_Project — Sistema de recomendación de productos
Actividad formativa GitHub Copilot | INACAP | Unidad 3, semana 8

## Objetivo
Explorar la asistencia de IA en programación y aplicar aprendizaje automático supervisado mediante K vecinos más cercanos (KNN).

## Datos y metodología
El CSV contiene 90 registros sintéticos, 30 por categoría (audífonos, teclado y monitor). Las tres características numéricas representan preferencias de presupuesto, multimedia y productividad en escala de 1 a 10. Se utiliza 80 % de los datos para entrenar y 20 % para evaluar, con semilla 42 y partición estratificada. El modelo clasifica el perfil según sus cinco vecinos más cercanos. Es una demostración educativa, no un recomendador validado con clientes reales.

## Ejecución
```bash
python -m pip install -r requirements.txt
python recommendation_system.py
```
La exactitud en datos sintéticos no garantiza rendimiento real.

## Procedimiento y evidencias
1. Se creó la cuenta y el repositorio público AI_Project con README y .gitignore de Python.
2. Se incorporó el código base preparado con ChatGPT, junto con el CSV y las dependencias, mediante commits en GitHub.
3. Pendiente: solicitar o activar el acceso estudiantil a GitHub Copilot y clonar el repositorio desde Visual Studio Code:
```bash
git clone https://github.com/vitokoagrosuper-web/AI_Project.git
cd AI_Project
```
4. Pendiente: utilizar Copilot en VS Code con el prompt «Crea o revisa un sistema de recomendación de productos en Python con pandas y scikit-learn, usando KNeighborsClassifier con cinco vecinos, CSV con tres características y una etiqueta, división 80/20, exactitud y predicción de ejemplo». Revisar y registrar cambios.
5. Instalar dependencias, ejecutar el programa y guardar capturas reales de Copilot y de la terminal, sin datos sensibles.
6. Incorporar las capturas en una carpeta evidencias y enlazarlas en este README, por ejemplo: `![Ejecución](evidencias/ejecucion.png)`. Describir el proceso real.
7. Publicar los cambios con:
```bash
git add .
git commit -m "Completar evidencias de laboratorio"
git push origin HEAD
```
8. Entregar el enlace del repositorio en un Word con los datos del estudiante en el AAI.

## Conclusión
KNN permite ilustrar la clasificación de preferencias y la recomendación de categorías. La asistencia de Copilot debe complementarse con revisión humana, pruebas y documentación. La interacción efectiva con Copilot y las capturas del laboratorio están pendientes.

## Referencias
- https://docs.github.com/en/copilot
- https://docs.github.com/en/copilot/getting-started-with-github-copilot
