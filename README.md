# 🚗 Sistema Inteligente para la Predicción del Precio de Coches de Segunda Mano en España

![Logo UAC](https://upload.wikimedia.org/wikipedia/commons/thumb/1/1c/Escudo_de_la_Universidad_Andina_del_Cusco.png/200px-Escudo_de_la_Universidad_Andina_del_Cusco.png)

**UNIVERSIDAD ANDINA DEL CUSCO**  
**FACULTAD DE INGENIERÍA Y ARQUITECTURA**  
**ESCUELA PROFESIONAL DE INGENIERÍA DE SISTEMAS**

**INFORME DE PROYECTO FINAL DE ASIGNATURA INTEGRADORA / EPIS-AG-PF-001**

## 📌 Información Académica y Autores

*   **TÍTULO DEL PROYECTO:** Sistema Inteligente basado en Random Forest para la Predicción del Precio de Coches de Segunda Mano en España.
*   **Asignatura:** Inteligencia Artificial (Código: SIS070 – Ciclo X – Semestre 2026-II)
*   **Docente:** Mg. Ing. Juan Carlos Lazo Mamani
*   **Línea de Investigación:** Inteligencia Artificial y Ciencia de Datos
*   **Atributos del Graduado Abordados:** AG-C06 (Aprendizaje a lo Largo de la Vida), AG-C07 (Conocimientos de Computación), AG-C08 (Análisis de Problemas), AG-C10 (Indagación).

**Autores:**
*   **DELGADO CCORIHUAMAN, Hamlet Nayeli** – Código: 020201359c
*   **LEVA AYTE, Kelma Ivonne** – Código: 016100868f

---

## 📖 Resumen del Proyecto

El presente proyecto aborda la problemática de la asimetría de información en el mercado de vehículos de segunda mano en España. Para resolverlo, se implementó un sistema de Inteligencia Artificial basado en el algoritmo **Random Forest Regressor**, capaz de predecir el precio de un vehículo a partir de sus características técnicas y comerciales (marca, año, kilometraje, potencia, combustible, etc.) extraídas del portal Autohero.

Se utilizó la metodología **CRISP-ML(Q)** para estructurar el ciclo de vida del modelo, abarcando desde la comprensión del negocio y los datos, hasta el despliegue de una interfaz funcional para el usuario final.

---

## ⚙️ Flujo de Trabajo (Pipeline)

1.  **Análisis Exploratorio de Datos (EDA):** Procesamiento del dataset original (~6,400 registros). Análisis de distribuciones de precios, matriz de correlación, detección de valores atípicos y frecuencias de variables categóricas.
2.  **Preprocesamiento:** Limpieza de formatos monetarios españoles (ej. `17.618 €` a `17618.0`), extracción de la marca y modelo desde el título del anuncio, imputación de nulos y codificación *One-Hot Encoding* para variables categóricas.
3.  **Modelado y Experimentación:**
    *   **Línea Base:** Regresión Lineal (descartada por inestabilidad numérica frente a outliers).
    *   **Modelo Principal:** Random Forest optimizado mediante `GridSearchCV` (validación cruzada 5-fold).
    *   **Alternativa:** Gradient Boosting Regressor.
4.  **Evaluación:** Uso de métricas estándar de regresión: **R², MAE y RMSE**. Interpretación de resultados mediante gráficos de importancia de variables y análisis de residuos.
5.  **Despliegue:** Creación de una interfaz web interactiva usando **Streamlit**.

---

## 📊 Resultados Principales

*   El modelo **Random Forest** logró un **R² = 0.59**, un **MAE de 2,595.78 €** y un **RMSE de 3,586.56 €** en el conjunto de prueba (15% de los datos).
*   Las variables más influyentes en la predicción del precio fueron: **Antigüedad, Kilometraje y Potencia (CV)**.
*   El análisis de residuos demostró una distribución aceptable, validando la capacidad de generalización del modelo para el mercado español.

---

## 🖼️ Evidencias Visuales

**1. Distribución del Precio y Correlaciones (EDA)**
![Análisis Exploratorio](reports/figures/01_hist_price.png)
![Matriz de Correlación](reports/figures/04_corr.png)

**2. Importancia de las Variables y Residuos del Modelo**
![Importancia de Variables](reports/figures/06_feature_importance.png)
![Residuos](reports/figures/07_residuals.png)

**3. Interfaz Funcional (Streamlit)**
![Interfaz Streamlit](reports/evidencia_streamlit.png)

---

## 📂 Estructura del Repositorio


proyecto-ia-coches-sis070/
├── data/               # Conjunto de datos original (autohero_coches_detalles.csv)
├── models/             # Modelo entrenado (.pkl) y métricas (.json)
├── reports/            # Figuras generadas y capturas de pantalla
├── src/                # Código fuente
│   ├── preprocessing.py # Limpieza y transformación de datos
│   ├── eda.py           # Generación de gráficos exploratorios
│   ├── train_model.py   # Entrenamiento, optimización y evaluación
│   └── app.py           # Interfaz web en Streamlit
├── notebooks/          # Cuadernos Jupyter con salidas visibles (EDA y Modelado)
├── docs/               # Fichas de análisis de papers en inglés
├── requirements.txt    # Dependencias del proyecto
└── README.md           # Documentación principal



# 🚗 Proyecto IA - Predicción de Precios de Coches

Sistema inteligente basado en Machine Learning y Random Forest para estimar el precio de vehículos usados en el mercado español.

## 🚀 Requisitos e Instalación

- Python 3.10+ (Probado en Python 3.12).
- Git instalado.
- Visual Studio Code.
- Conexión a Internet para instalar las dependencias.

### Paso 1: Clonar el repositorio

```bash
git clone https://github.com/Kel-lev/proyecto-ia-coches-sis070.git
cd proyecto-ia-coches-sis070
```

### Paso 2: Crear y activar el entorno virtual

**En Windows (PowerShell):**

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
```

**En Windows (CMD):**

```cmd
python -m venv venv
venv\Scripts\activate
```


### Paso 3: Instalar las dependencias

Actualizar pip:

```bash
python -m pip install --upgrade pip
```

Instalar las librerías del proyecto:

```bash
pip install -r requirements.txt
```

---

## 💻 Ejecución del Proyecto

Ejecutar los siguientes comandos en orden, desde la carpeta principal del proyecto y con el entorno virtual activado.

### 1. Análisis Exploratorio de Datos (EDA)

Genera gráficos y permite analizar la distribución y características de los datos.

```bash
python src/eda.py
```

Las figuras generadas se almacenan en la carpeta `reports/`.

### 2. Preprocesamiento de datos

Limpia y prepara los datos para el entrenamiento del modelo.

```bash
python src/preprocessing.py
```

### 3. Entrenamiento y optimización del modelo

Entrena el modelo de Machine Learning utilizando Random Forest y optimización de hiperparámetros mediante GridSearchCV.

```bash
python src/train_model.py
```

### 4. Aplicación web con Streamlit

Inicia la interfaz web para realizar predicciones de precios de vehículos usados.

```bash
python -m streamlit run src/app.py
```

La aplicación estará disponible en el navegador mediante la siguiente dirección:

http://localhost:8501

---

## 🧠 Tecnologías Utilizadas

- **Python 3.12:** Lenguaje de programación principal.
- **Pandas:** Manipulación y análisis de datos.
- **NumPy:** Operaciones numéricas.
- **Matplotlib:** Visualización de datos.
- **Seaborn:** Análisis gráfico y estadístico.
- **Scikit-learn:** Desarrollo y entrenamiento del modelo de Machine Learning.
- **Random Forest:** Algoritmo de predicción de precios.
- **GridSearchCV:** Optimización de hiperparámetros.
- **Streamlit:** Desarrollo de la aplicación web.
- **Joblib:** Almacenamiento y carga del modelo entrenado.

---

## 📊 Funcionalidades del Proyecto

- Análisis exploratorio de datos de vehículos usados.
- Limpieza y preprocesamiento de datos.
- Visualización de la distribución de precios.
- Identificación de las variables más importantes.
- Entrenamiento de un modelo Random Forest.
- Optimización de hiperparámetros mediante GridSearchCV.
- Predicción del precio de vehículos usados.
- Interfaz web interactiva desarrollada con Streamlit.

