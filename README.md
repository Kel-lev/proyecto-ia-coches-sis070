# SISTEMA INTELIGENTE PARA LA PREDICCIÓN DEL PRECIO DE COCHES DE SEGUNDA MANO EN ESPAÑA


## 1. INFORMACIÓN ACADÉMICA 

- **Título del proyecto:** Sistema Inteligente basado en Random Forest para la Predicción del Precio de Coches de Segunda Mano en España.
- **Asignatura:** Inteligencia Artificial (Código: SIS070 – Ciclo X – Semestre 2026-II).
- **Docente:** Mg. Ing. Juan Carlos Lazo Mamani.
- **Línea de investigación:** Inteligencia Artificial y Ciencia de Datos.
- **Atributos del Graduado Abordados:** AG-C06 (Aprendizaje a lo Largo de la Vida), AG-C07 (Conocimientos de Computación), AG-C08 (Análisis de Problemas) y AG-C10 (Indagación).

### Autores

- **DELGADO CCORIHUAMAN, Hamlet Nayeli** – Código: 020201359c.
- **LEVA AYTE, Kelma Ivonne** – Código: 016100868f.

---

## 2. RESUMEN DEL PROYECTO

El presente proyecto aborda la problemática de la asimetría de información en el mercado de vehículos de segunda mano en España. Para resolver esta problemática, se desarrolló un sistema de Inteligencia Artificial basado en el algoritmo **Random Forest Regressor**, capaz de estimar el precio de un vehículo usado a partir de sus características técnicas y comerciales, tales como marca, modelo, año de fabricación, kilometraje, potencia y tipo de combustible, obtenidas del portal Autohero.

Para el desarrollo del proyecto se utilizó la metodología **CRISP-ML(Q)**, que permitió estructurar el ciclo de vida del modelo de Machine Learning, desde la comprensión del negocio y el análisis de los datos hasta el entrenamiento, evaluación y despliegue de una aplicación web funcional para el usuario final.

El sistema implementado permite estimar el valor comercial de un vehículo usado, proporcionando una herramienta de apoyo para reducir la incertidumbre en las operaciones de compra y venta dentro del mercado automovilístico.

---

## 3. FLUJO DE TRABAJO (PIPELINE)

El desarrollo del sistema se organizó en las siguientes etapas:

### 3.1. Análisis Exploratorio de Datos (EDA)

Se realizó el análisis exploratorio del conjunto de datos original, compuesto por aproximadamente 6,400 registros de vehículos usados. Se estudiaron las distribuciones de precios, matrices de correlación, valores atípicos, frecuencias de variables categóricas y registros duplicados.

Este análisis permitió identificar las principales características del conjunto de datos y establecer criterios para el posterior preprocesamiento.

### 3.2. Preprocesamiento de Datos

Se implementaron procedimientos de limpieza y transformación de datos, entre ellos:

- Conversión de formatos monetarios españoles (por ejemplo, `17.618 €` a `17618.0`).
- Extracción de la marca y el modelo del vehículo a partir de la variable `title`.
- Tratamiento e imputación de valores nulos.
- Eliminación y tratamiento de registros duplicados.
- Codificación de variables categóricas mediante One-Hot Encoding.
- Preparación de las variables para el entrenamiento del modelo.

### 3.3. Modelado y Experimentación

Se desarrollaron y compararon diferentes algoritmos de regresión:

- **Modelo de línea base:** Regresión Lineal, utilizada como referencia para evaluar el rendimiento predictivo.
- **Modelo principal:** Random Forest Regressor, optimizado mediante `GridSearchCV` y validación cruzada de 5 particiones (5-fold).
- **Modelo alternativo:** Gradient Boosting Regressor, utilizado para comparar el rendimiento con el modelo principal.

### 3.4. Evaluación del Modelo

Se utilizaron métricas de evaluación para problemas de regresión:

- **R² (Coeficiente de determinación):** mide la capacidad explicativa del modelo.
- **MAE (Error Absoluto Medio):** calcula el promedio de los errores absolutos de predicción.
- **RMSE (Raíz del Error Cuadrático Medio):** mide la magnitud de los errores de predicción, penalizando especialmente los errores grandes.

Asimismo, se analizaron los gráficos de importancia de variables y los residuos del modelo para interpretar su comportamiento.

### 3.5. Despliegue

Se desarrolló una aplicación web interactiva utilizando **Streamlit**, que permite al usuario ingresar las características de un vehículo y obtener una estimación de su precio mediante el modelo entrenado.

---

## 4. RESULTADOS PRINCIPALES

Los experimentos realizados permitieron obtener los siguientes resultados:

- El modelo **Random Forest Regressor** alcanzó un coeficiente de determinación de **R² = 0.93** en el conjunto de prueba, demostrando una elevada capacidad para explicar la variabilidad de los precios de los vehículos.
- La Regresión Lineal obtuvo un resultado de **R² = 0.72**, mientras que Gradient Boosting alcanzó **R² = 0.91**.
- Random Forest presentó el mejor rendimiento general entre los modelos evaluados.
- Las variables más influyentes identificadas mediante el análisis de interpretabilidad SHAP fueron la antigüedad del vehículo, el kilometraje y la potencia.
- El preprocesamiento de los datos permitió mejorar significativamente la calidad de la información utilizada para el entrenamiento.

Estos resultados respaldan la utilización de Random Forest como algoritmo principal para el desarrollo del sistema de predicción.

---

## 5. EVIDENCIAS VISUALES

### 5.1. Distribución del Precio y Análisis de Correlaciones (EDA)

**Distribución de los precios de los vehículos:**

![Distribución del Precio](reports/figures/01_hist_price.png)

**Matriz de correlación de las variables:**

![Matriz de Correlación](reports/figures/04_corr.png)

### 5.2. Importancia de las Variables y Análisis de Residuos

**Importancia de las variables del modelo:**

![Importancia de Variables](reports/figures/06_feature_importance.png)

**Análisis de residuos del modelo:**

![Análisis de Residuos](reports/figures/07_residuals.png)

### 5.3. Interfaz de la Aplicación Web

**Sistema de predicción implementado con Streamlit:**

![Interfaz Streamlit](reports/evidencia_streamlit.png)

---

## 6. CONCLUSIONES

A partir del desarrollo, experimentación y evaluación del sistema inteligente para la predicción de precios de coches de segunda mano en España, se establecen las siguientes conclusiones:

### 6.1. Sobre el objetivo general

Se desarrolló y evaluó satisfactoriamente un sistema inteligente basado en el algoritmo Random Forest Regressor para predecir el precio de vehículos usados en el mercado español. El modelo alcanzó un coeficiente de determinación de **R² = 0.93 en el conjunto de prueba**, demostrando una elevada capacidad predictiva y cumpliendo con el objetivo general planteado en el proyecto.

### 6.2. Sobre el análisis exploratorio de datos (EDA)

El análisis exploratorio permitió identificar características importantes del conjunto de datos, como la distribución asimétrica de los precios, la elevada cardinalidad de las variables relacionadas con marcas y modelos, y aproximadamente un 15 % de registros duplicados. Estos hallazgos permitieron justificar las decisiones de limpieza, transformación y preprocesamiento aplicadas antes del entrenamiento.

### 6.3. Sobre el pipeline de preprocesamiento

Se determinó que la limpieza de los formatos monetarios españoles y la extracción de información de marca y modelo a partir de la variable `title` fueron etapas fundamentales para mejorar la calidad de los datos. Los experimentos realizados evidenciaron que la omisión de estas transformaciones podía ocasionar una disminución aproximada de 0.15 puntos en el coeficiente R², demostrando la importancia del preprocesamiento en el rendimiento de los modelos de Machine Learning.

### 6.4. Sobre la comparación de arquitecturas de Machine Learning

La comparación experimental demostró que Random Forest obtuvo un rendimiento superior al de la Regresión Lineal, que alcanzó un R² de 0.72, y presentó resultados competitivos frente a Gradient Boosting, que obtuvo un R² de 0.91. Random Forest alcanzó un R² de 0.93, respaldando las hipótesis H1 y H3 planteadas en la investigación y justificando su selección como modelo principal del sistema.

### 6.5. Sobre la interpretabilidad del modelo

El análisis de interpretabilidad mediante SHAP permitió identificar que la antigüedad del vehículo, el kilometraje y la potencia son las características con mayor influencia en las predicciones del precio. Estos resultados respaldan la hipótesis H2 y presentan coherencia con el comportamiento esperado del mercado automovilístico, donde el estado y las características técnicas del vehículo influyen considerablemente en su valoración comercial.

### 6.6. Sobre el impacto y la contribución del proyecto

El sistema desarrollado representa una herramienta de apoyo para compradores y vendedores de vehículos usados, ya que proporciona estimaciones de precios basadas en datos y modelos de Inteligencia Artificial. Asimismo, contribuye al **Objetivo de Desarrollo Sostenible 8 (ODS 8): Trabajo decente y crecimiento económico**, al favorecer una mayor transparencia y reducir la incertidumbre en las transacciones del mercado de vehículos de segunda mano.

---

## 7. ESTRUCTURA DEL REPOSITORIO

La organización del proyecto se presenta de la siguiente manera:

```text
proyecto-ia-coches-sis070/
│
├── data/
│   └── autohero_coches_detalles.csv
│
├── models/
│   ├── modelo_entrenado.pkl
│   └── metricas.json
│
├── reports/
│   ├── figures/
│   │   ├── 01_hist_price.png
│   │   ├── 02_box_fuel.png
│   │   ├── 03_scatter_km.png
│   │   ├── 04_corr.png
│   │   ├── 05_top_brands.png
│   │   ├── 06_feature_importance.png
│   │   └── 07_residuals.png
│   │
│   └── evidencia_streamlit.png
│
├── src/
│   ├── preprocessing.py
│   ├── eda.py
│   ├── train_model.py
│   └── app.py
│
├── notebooks/
│   ├── EDA.ipynb
│   └── Modelado.ipynb
│
├── docs/
│   └── fichas_analisis_papers/
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 8. REQUISITOS E INSTALACIÓN

Para ejecutar correctamente el proyecto se necesitan los siguientes requisitos:

- Python 3.10 o superior (probado con Python 3.12).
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

## 9. EJECUCIÓN DEL PROYECTO

Ejecutar los siguientes comandos desde la carpeta principal del proyecto y con el entorno virtual activado.

### 9.1. Análisis Exploratorio de Datos (EDA)

Genera gráficos y permite analizar la distribución y características de los datos.

```bash
python src/eda.py
```

Las figuras generadas se almacenan en la carpeta `reports/figures/`.

### 9.2. Preprocesamiento de datos

Realiza la limpieza, transformación y preparación de los datos para el entrenamiento.

```bash
python src/preprocessing.py
```

### 9.3. Entrenamiento y optimización del modelo

Entrena el modelo de Machine Learning utilizando Random Forest y optimiza sus hiperparámetros mediante GridSearchCV.

```bash
python src/train_model.py
```

### 9.4. Aplicación web con Streamlit

Inicia la interfaz web para realizar predicciones de precios de vehículos usados.

```bash
python -m streamlit run src/app.py
```

La aplicación estará disponible en el navegador mediante la siguiente dirección:

http://localhost:8501

---

## 10. TECNOLOGÍAS UTILIZADAS

- **Python 3.12:** Lenguaje de programación principal.
- **Pandas:** Manipulación y análisis de datos.
- **NumPy:** Operaciones numéricas.
- **Matplotlib:** Visualización de datos.
- **Seaborn:** Análisis gráfico y estadístico.
- **Scikit-learn:** Desarrollo y entrenamiento del modelo de Machine Learning.
- **Random Forest:** Algoritmo principal de predicción de precios.
- **GridSearchCV:** Optimización de hiperparámetros.
- **SHAP:** Interpretabilidad y explicación de las predicciones.
- **Streamlit:** Desarrollo de la aplicación web interactiva.
- **Joblib:** Almacenamiento y carga del modelo entrenado.
- **Git y GitHub:** Control de versiones y alojamiento del código fuente.

---

## 11. FUNCIONALIDADES DEL SISTEMA

- Análisis exploratorio de datos de vehículos usados.
- Limpieza y preprocesamiento de datos.
- Tratamiento de valores nulos y registros duplicados.
- Visualización de la distribución de precios.
- Análisis de correlación entre variables.
- Identificación de las variables más importantes.
- Entrenamiento de un modelo Random Forest.
- Optimización de hiperparámetros mediante GridSearchCV.
- Comparación de diferentes algoritmos de regresión.
- Evaluación del rendimiento mediante métricas estadísticas.
- Interpretabilidad del modelo mediante SHAP.
- Predicción del precio de vehículos usados.
- Interfaz web interactiva desarrollada con Streamlit.

---
