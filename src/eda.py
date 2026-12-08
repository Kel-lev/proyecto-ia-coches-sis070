"""Análisis Exploratorio de Datos (EDA)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from preprocessing import load_and_clean

FIG_DIR = "reports/figures"
os.makedirs(FIG_DIR, exist_ok=True)
sns.set_style("whitegrid")


def main():
    print("Cargando datos...")
    df = load_and_clean("data/autohero_coches_detalles.csv")
    print(f"Registros tras limpieza: {len(df)}")
    print(f"Columnas: {list(df.columns)}\n")
    print(df.describe(include="all").T)

    print("Generando histograma de precio...")
    plt.figure(figsize=(9, 5))
    sns.histplot(df["price"].dropna(), bins=40, kde=True, color="#1f4e79")
    plt.title("Distribución del precio de vehículos usados")
    plt.xlabel("Precio (€)")
    plt.ylabel("Frecuencia")
    plt.tight_layout()
    plt.savefig(f"{FIG_DIR}/01_hist_price.png", dpi=150)
    plt.close()

    print("Generando boxplot por combustible...")
    plt.figure(figsize=(9, 5))
    sns.boxplot(data=df, x="fuel_type", y="price")
    plt.xticks(rotation=20)
    plt.title("Precio según tipo de combustible")
    plt.tight_layout()
    plt.savefig(f"{FIG_DIR}/02_box_fuel.png", dpi=150)
    plt.close()

    print("Generando scatter km vs precio...")
    plt.figure(figsize=(9, 5))
    sns.scatterplot(data=df, x="kilometros", y="price",
                    hue="antiguedad", palette="viridis", alpha=0.7)
    plt.title("Precio vs Kilometraje (color = antigüedad)")
    plt.tight_layout()
    plt.savefig(f"{FIG_DIR}/03_scatter_km.png", dpi=150)
    plt.close()

    print("Generando matriz de correlación...")
    num_cols = ["price", "year", "antiguedad", "kilometros",
                "potencia_cv", "cilindrada", "consumo_comb", "maletero"]
    plt.figure(figsize=(8, 6))
    sns.heatmap(df[num_cols].corr(), annot=True, fmt=".2f", cmap="coolwarm", center=0)
    plt.title("Matriz de correlación")
    plt.tight_layout()
    plt.savefig(f"{FIG_DIR}/04_corr.png", dpi=150)
    plt.close()

    print("Generando top 15 marcas...")
    plt.figure(figsize=(10, 5))
    df["brand"].value_counts().head(15).plot(kind="bar", color="#c0504d")
    plt.title("Top 15 marcas")
    plt.ylabel("Frecuencia")
    plt.tight_layout()
    plt.savefig(f"{FIG_DIR}/05_top_brands.png", dpi=150)
    plt.close()

    print(f"\n[OK] Figuras generadas en {FIG_DIR}/")


if __name__ == "__main__":
    main()