# Ficha 1 — Breiman (2001): Random Forests

**Referencia APA:** Breiman, L. (2001). Random forests. *Machine Learning, 45*(1), 5–32. https://doi.org/10.1023/A:1010933404324

**Tipo:** Artículo seminal — revista Scopus Q1

**Idioma:** Inglés

**Problema que resuelve:** Los árboles de decisión individuales tienden al sobreajuste y tienen alta varianza. Breiman busca un método que mantenga la interpretabilidad de los árboles pero reduzca el error de generalización.

**Aporte principal:** Propone Random Forest, un ensamble que combina **bagging** (muestreo bootstrap) con **selección aleatoria de características** en cada nodo. La predicción final es el promedio de todos los árboles.

**Aplicación al proyecto:** Es el fundamento teórico del modelo principal. Se aplican directamente los hiperparámetros `n_estimators`, `max_features`, `max_depth` y `min_samples_leaf` descritos por el autor.

**Limitaciones:** No maneja bien variables categóricas de alta cardinalidad sin preprocesamiento previo (por eso en el proyecto se aplica One-Hot Encoding a `model` y `brand`).

**Cita textual relevante:** "The generalization error of a forest of tree classifiers depends on the strength of the individual trees in the forest and the correlation between them" (Breiman, 2001, p. 6).