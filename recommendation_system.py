"""Recomendación de categorías de productos mediante KNN."""
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

FEATURES = ['feature1', 'feature2', 'feature3']

def main():
    data = pd.read_csv(Path(__file__).with_name('products.csv'))
    X_train, X_test, y_train, y_test = train_test_split(
        data[FEATURES], data['label'], test_size=0.2,
        random_state=42, stratify=data['label'])
    model = KNeighborsClassifier(n_neighbors=5)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    print(f'Exactitud de prueba: {accuracy_score(y_test, predictions):.2%}')
    example = pd.DataFrame([[1.5, 8.0, 4.5]], columns=FEATURES)
    print('Producto recomendado:', model.predict(example)[0])

if __name__ == '__main__':
    main()
