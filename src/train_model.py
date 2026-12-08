"""Entrenamiento del modelo Random Forest + comparación de arquitecturas."""
import os
import json
import joblib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
from sklearn.impute import SimpleImputer

from preprocessing import load_and_clean

RANDOM_STATE = 42
MODEL_DIR = "models"
FIG_DIR = "reports/figures"
os.makedirs(MODEL_DIR, exist_ok=True)
os.makedirs(FIG_DIR, exist_ok=True)
sns.set_style("whitegrid")


def build_pipeline(model):
    num_cols = ["year", "antiguedad", "kilometros", "potencia_cv",
                "cilindrada", "num_puertas", "num_asientos",
                "ancho_coche", "largo_coche", "alto_coche",
                "maletero", "consumo_comb"]
    cat_cols = ["fuel_type", "transmission", "traction",
                "vehicle_type", "brand", "model", "color", "interior"]

    num_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
    cat_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="constant", fill_value="Desconocido")),
        ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])
    preprocessor = ColumnTransformer([
        ("num", num_pipe, num_cols),
        ("cat", cat_pipe, cat_cols),
    ])
    return Pipeline([("preprocessor", preprocessor), ("model", model)])


def evaluate(model, X_test, y_test, name):
    y_pred = model.predict(X_test)
    r2 = r2_score(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)
    rmse = float(np.sqrt(mean_squared_error(y_test, y_pred)))
    print(f"\n--- {name} ---")
    print(f"R2   = {r2:.4f}")
    print(f"MAE  = {mae:,.2f} EUR")
    print(f"RMSE = {rmse:,.2f} EUR")
    return {"model": name, "r2": float(r2), "mae": float(mae), "rmse": float(rmse)}


def main():
    print("Cargando datos...")
    df = load_and_clean("data/autohero_coches_detalles.csv")
    df = df.dropna(subset=["price"]).copy()
    print(f"Registros utiles: {len(df)}")

    q1, q99 = df["price"].quantile([0.01, 0.99])
    df = df[(df["price"] >= q1) & (df["price"] <= q99)].copy()
    print(f"Tras filtrar outliers: {len(df)}")

    X = df.drop(columns=["price"])
    y = df["price"]

    X_train, X_temp, y_train, y_temp = train_test_split(
        X, y, test_size=0.30, random_state=RANDOM_STATE)
    X_val, X_test, y_val, y_test = train_test_split(
        X_temp, y_temp, test_size=0.50, random_state=RANDOM_STATE)
    print(f"Train: {len(X_train)} | Val: {len(X_val)} | Test: {len(X_test)}")

    print("\nEntrenando linea base (Regresion Lineal)...")
    baseline = build_pipeline(LinearRegression())
    baseline.fit(X_train, y_train)
    res_baseline = evaluate(baseline, X_test, y_test, "Linea Base - Regresion Lineal")

    print("\nEntrenando Random Forest con GridSearchCV (esto tarda 5-10 min)...")
    rf_pipe = build_pipeline(RandomForestRegressor(random_state=RANDOM_STATE, n_jobs=-1))
    param_grid = {
        "model__n_estimators": [100, 200, 300],
        "model__max_depth": [10, 20, 30, None],
        "model__min_samples_leaf": [1, 2, 4],
        "model__max_features": ["sqrt", "log2", 0.3],
    }
    grid = GridSearchCV(rf_pipe, param_grid, cv=5, scoring="r2", n_jobs=-1, verbose=2)
    grid.fit(X_train, y_train)
    print(f"\nMejores hiperparametros: {grid.best_params_}")
    rf_best = grid.best_estimator_
    res_rf = evaluate(rf_best, X_test, y_test, "Modelo Principal - Random Forest")

    print("\nEntrenando Gradient Boosting...")
    gb_pipe = build_pipeline(GradientBoostingRegressor(random_state=RANDOM_STATE))
    gb_pipe.fit(X_train, y_train)
    res_gb = evaluate(gb_pipe, X_test, y_test, "Alternativa - Gradient Boosting")

    joblib.dump(rf_best, f"{MODEL_DIR}/random_forest.pkl")
    with open(f"{MODEL_DIR}/metrics.json", "w", encoding="utf-8") as f:
        json.dump([res_baseline, res_rf, res_gb], f, indent=2, ensure_ascii=False)

    print("\nGenerando grafico de importancia de variables...")
    preprocessor = rf_best.named_steps["preprocessor"]
    model = rf_best.named_steps["model"]
    feature_names = preprocessor.get_feature_names_out()
    importances = pd.Series(model.feature_importances_, index=feature_names)
    top = importances.sort_values(ascending=False).head(20)

    plt.figure(figsize=(10, 7))
    top[::-1].plot(kind="barh", color="#1f4e79")
    plt.title("Top 20 variables mas importantes (Random Forest)")
    plt.tight_layout()
    plt.savefig(f"{FIG_DIR}/06_feature_importance.png", dpi=150)
    plt.close()

    print("Generando grafico de residuos...")
    y_pred = rf_best.predict(X_test)
    residuals = y_test - y_pred
    plt.figure(figsize=(8, 5))
    plt.scatter(y_pred, residuals, alpha=0.5)
    plt.axhline(0, color="red", linestyle="--")
    plt.xlabel("Precio predicho (EUR)")
    plt.ylabel("Residuo (EUR)")
    plt.title("Grafico de residuos - Random Forest")
    plt.tight_layout()
    plt.savefig(f"{FIG_DIR}/07_residuals.png", dpi=150)
    plt.close()

    print("\n[OK] Modelo guardado en models/random_forest.pkl")
    print("[OK] Metricas en models/metrics.json")
    print("[OK] Figuras en reports/figures/")


if __name__ == "__main__":
    main()