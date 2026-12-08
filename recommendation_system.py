"""Clasificación de categorías de productos mediante KNN normalizado."""
from pathlib import Path

import pandas as pd
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay, accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = ["feature1", "feature2", "feature3"]
TARGET = "label"


def main():
    data_path = Path(__file__).with_name("products.csv")
    data = pd.read_csv(data_path)

    required_columns = FEATURES + [TARGET]
    missing_columns = [column for column in required_columns if column not in data.columns]
    if missing_columns:
        raise ValueError(f"Faltan columnas requeridas en {data_path.name}: {missing_columns}")

    # Eliminar filas que no pueden utilizarse para entrenar o evaluar el modelo.
    data = data[required_columns].dropna()
    if data.empty:
        raise ValueError("No hay filas completas para entrenar el modelo.")
    if data[TARGET].nunique() < 2:
        raise ValueError("Se necesitan al menos dos categorías distintas en 'label'.")

    X = data[FEATURES]
    y = data[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )

    # El escalador se ajusta únicamente con X_train para evitar filtración de datos.
    model = Pipeline(
        steps=[
            ("scaler", StandardScaler()),
            ("knn", KNeighborsClassifier(n_neighbors=5)),
        ]
    )
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    labels = model.named_steps["knn"].classes_
    matrix = confusion_matrix(y_test, predictions, labels=labels)

    print(f"Exactitud de prueba: {accuracy_score(y_test, predictions):.2%}")
    print("\nMatriz de confusión (filas = categoría real, columnas = predicha):")
    print(pd.DataFrame(matrix, index=labels, columns=labels))

    # Ejemplo: las características deben estar en la misma escala original que el CSV;
    # el Pipeline aplica StandardScaler automáticamente.
    example = pd.DataFrame([[1.5, 8.0, 4.5]], columns=FEATURES)
    recommended_category = model.predict(example)[0]
    print("\nCategoría predicha para el producto de ejemplo:", recommended_category)


if __name__ == "__main__":
    main()
