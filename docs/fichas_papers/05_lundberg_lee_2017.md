# Ficha 5 — Lundberg & Lee (2017)

**Referencia APA:** Lundberg, S. M., & Lee, S.-I. (2017). A unified approach to interpreting model predictions. *Advances in Neural Information Processing Systems, 30*, 4765–4774.

**Tipo:** Paper de conferencia NeurIPS (la conferencia más prestigiosa de ML)

**Idioma:** Inglés

**Problema:** Los modelos de caja negra (como Random Forest o redes neuronales) no son interpretables, lo que limita su uso en decisiones críticas.

**Aporte principal:** Introduce **SHAP** (SHapley Additive exPlanations), un método basado en teoría de juegos cooperativos que asigna a cada variable una contribución cuantificable a la predicción individual y global.

**Aplicación al proyecto:** Se usa para interpretar la importancia de variables del Random Forest en la Sección 4.1 del informe. Permite identificar qué características (antigüedad, kilometraje, potencia) pesan más en el precio.

**Limitaciones:** Costo computacional alto en modelos con muchas features (en nuestro caso ~80 tras One-Hot Encoding, es viable).

**Conclusión aplicable:** "SHAP values provide a unified measure of feature importance that is consistent and locally accurate" (Lundberg & Lee, 2017, p. 4765).