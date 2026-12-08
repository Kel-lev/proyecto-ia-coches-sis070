"""
Módulo de preprocesamiento para el dataset autohero_coches_detalles.
"""
import re
import numpy as np
import pandas as pd


def _to_float_es(value):
    if pd.isna(value):
        return np.nan
    s = str(value).strip()
    if s == "" or s.lower() in {"no encontrado", "nan", "none"}:
        return np.nan
    s = re.sub(r"[€a-zA-Z/]", "", s).strip()
    s = s.replace(".", "").replace(",", ".")
    s = re.sub(r"[^\d\.]", "", s)
    try:
        return float(s)
    except ValueError:
        return np.nan


def parse_price(val):
    return _to_float_es(val)


def parse_km(val):
    return _to_float_es(val)


def parse_power_cv(val):
    if pd.isna(val):
        return np.nan
    m = re.search(r"(\d+)\s*CV", str(val))
    if m:
        return float(m.group(1))
    m = re.search(r"(\d+)", str(val))
    return float(m.group(1)) if m else np.nan


def parse_ccm(val):
    if pd.isna(val):
        return np.nan
    m = re.search(r"(\d+)", str(val))
    return float(m.group(1)) if m else np.nan


def parse_cm(val):
    if pd.isna(val):
        return np.nan
    m = re.search(r"(\d+)", str(val))
    return float(m.group(1)) if m else np.nan


def parse_liters(val):
    if pd.isna(val):
        return np.nan
    m = re.search(r"(\d+)", str(val))
    return float(m.group(1)) if m else np.nan


def parse_date(val):
    if pd.isna(val):
        return pd.NaT
    try:
        return pd.to_datetime(val, format="%d.%m.%Y", errors="coerce")
    except Exception:
        return pd.NaT


def parse_consumption_combined(val):
    if pd.isna(val):
        return np.nan
    m = re.search(r"([\d,\.]+)\s*l/100 km \(Combinado\)", str(val))
    if m:
        return float(m.group(1).replace(",", "."))
    return np.nan


def extract_brand(title):
    if pd.isna(title):
        return "Desconocido"
    return str(title).strip().split()[0]


def extract_model(title):
    if pd.isna(title):
        return "Desconocido"
    parts = str(title).strip().split(maxsplit=1)
    return parts[1] if len(parts) > 1 else "Desconocido"


def load_and_clean(csv_path):
    df = pd.read_csv(csv_path, encoding="utf-8-sig")

    df["url_base"] = df["url"].astype(str).str.split("?").str[0]
    df = df.drop_duplicates(subset="url_base").drop(columns="url_base")

    df["price"] = df["price"].apply(parse_price)
    df["precio_oferta"] = df["precio_oferta"].apply(parse_price)
    df["kilometros"] = df["kilometros"].apply(parse_km)
    df["potencia_cv"] = df["potencia"].apply(parse_power_cv)
    df["cilindrada"] = df["cilindrada"].apply(parse_ccm)
    df["ancho_coche"] = df["ancho_coche"].apply(parse_cm)
    df["largo_coche"] = df["largo_coche"].apply(parse_cm)
    df["alto_coche"] = df["alto_coche"].apply(parse_cm)
    df["maletero"] = df["maletero"].apply(parse_liters)
    df["consumo_comb"] = df["consumo"].apply(parse_consumption_combined)

    df["primera_matriculacion"] = df["primera_matriculacion"].apply(parse_date)
    df["year"] = df["primera_matriculacion"].dt.year
    df["antiguedad"] = 2026 - df["year"]

    df["brand"] = df["title"].apply(extract_brand)
    df["model"] = df["title"].apply(extract_model)

    df["fuel_type"] = df["gasolina"].fillna("Desconocido")
    df["transmission"] = (
        df["transiccion"].astype(str)
        .str.replace("Cambio tipo ", "", regex=False)
        .replace("nan", "Desconocido")
    )
    df["traction"] = (
        df["traccion"].astype(str)
        .str.replace("Tracción ", "", regex=False)
        .replace("nan", "Desconocido")
    )
    df["vehicle_type"] = df["tipo_vehiculo"].fillna("Desconocido")
    df["color"] = df["color"].fillna("Desconocido")
    df["interior"] = df["tapiceria"].fillna("Desconocido")
    df["accident"] = df["coche_accidentado_y_reparado"].fillna("Desconocido")

    for col in ["Error_Scraping", "url", "potencia", "gasolina",
                "transiccion", "traccion", "tipo_vehiculo", "tapiceria",
                "consumo", "ultima_revision", "fecha_itv_valida",
                "primera_matriculacion", "precio_oferta", "pais_origen"]:
        if col in df.columns:
            df = df.drop(columns=col)

    return df


if __name__ == "__main__":
    df = load_and_clean("data/autohero_coches_detalles.csv")
    print("Shape:", df.shape)
    print(df.head())