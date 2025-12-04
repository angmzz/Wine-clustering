# Informe EV3 - Wine Clustering

***Grupo:***   
Tomas Vega  
Ricardo Tapia  
Angel Gómez  
Natanael Yañez  

***Docente:*** Mauro M. Mercado F.

***Seccion:*** 001D

## 1. Análisis Exploratorio de Datos

### Descripción y Naturaleza del Dataset
El conjunto de datos sometido a estudio comprende los resultados de un análisis químico detallado realizado sobre vinos cultivados en una región específica de Italia. La muestra total consta de 178 observaciones ($n=178$), donde cada registro representa una muestra de vino descrita por 13 variables fisicoquímicas continuas ($p=13$). Entre las características analizadas se encuentran la concentración de alcohol, ácido málico, cenizas, alcalinidad, magnesio, fenoles totales, flavonoides, fenoles no flavonoides, proantocianidinas, intensidad del color, matiz, OD280/OD315 de vinos diluidos y prolina. Todas las variables presentan un tipo de dato numérico (`float64`), lo que facilita su procesamiento matemático directo.

### Estadísticas Descriptivas y Pre-procesamiento
Un análisis descriptivo preliminar reveló discrepancias significativas en las escalas de las distintas variables. A modo de ejemplo, la variable Proline presenta una media aproximada de $746.89$ con una desviación estándar de $314.91$, mientras que los fenoles no flavonoides oscilan en rangos mucho menores, con una media de $0.36$ y una desviación estándar de $0.12$.

Esta disparidad de magnitudes hace imperativa la aplicación de técnicas de pre-procesamiento. Específicamente, se aplicó una Estandarización (`StandardScaler`) a la totalidad de las variables.

**Justificación Teórica:**
La estandarización es crítica dado que K-Means es un algoritmo que fundamenta sus agrupamientos en distancias geométricas (generalmente la Distancia Euclidiana). Sin este escalado, las variables con mayores magnitudes numéricas (como la Prolina) dominarían desproporcionadamente el cálculo de la distancia, sesgando el modelo e ignorando variaciones sutiles en características de menor escala. Asimismo, el Análisis de Componentes Principales (PCA) busca direcciones de máxima varianza; sin estandarización, las variables con mayor varianza natural serían identificadas erróneamente como componentes principales. La transformación $z = \frac{x - \mu}{\sigma}$ garantiza que todas las características contribuyan equitativamente al análisis.

## 2. K-Means en el Espacio Original

### Experimentación y Determinación de K
Durante la fase de modelado, se evaluó el rendimiento del algoritmo K-Means para un rango de clústeres $k \in [2, 10]$. La selección del hiperparámetro óptimo se basó en la convergencia de dos criterios: el Método del Codo, que mostró un punto de inflexión discernible en la curva de inercia, y el análisis del Coeficiente de Silhouette, buscando maximizar la cohesión interna y la separación externa de los grupos.

La elección final fue $k=3$. Esta decisión matemática se ve reforzada por el contexto del dominio, dado que el conjunto de datos original procede de tres cultivadores distintos, sugiriendo una estructura natural de tres clases latentes.

### Evaluación del Modelo ($k=3$)

* **Inercia:** $1277.93$
* **Coeficiente de Silhouette:** $0.285$
* **Índice de Davies-Bouldin:** $1.39$
* **Índice Rand Ajustado (ARI):** $0.897$

Es notable que, a pesar de obtener un Coeficiente de Silhouette moderado (lo que indica cierta superposición en el espacio de 13 dimensiones), el alto valor del ARI ($\approx 0.90$) demuestra que el algoritmo logró recuperar la estructura de clases original con una precisión sobresaliente.

## 3. PCA: Reducción de Dimensionalidad

Con el objetivo de mitigar la "maldición de la dimensionalidad" y filtrar el ruido, se aplicó un Análisis de Componentes Principales (PCA). El estudio de la varianza explicada acumulada permitió determinar la cantidad mínima de componentes necesarios para preservar la información sustancial del dataset: se requieren 5 componentes para retener el 80% de la varianza, 8 componentes para el 90%, y 10 componentes para alcanzar el 95%.

## 4. K-Means en Espacio Reducido (Post-PCA)

Posteriormente, se entrenaron nuevos modelos K-Means operando sobre los datos transformados al subespacio de componentes principales. La comparación experimental destacó al modelo que utiliza únicamente las 2 primeras componentes principales (PCA-2) como el más eficiente.

### Evaluación Comparativa
La siguiente tabla resume el impacto de la reducción de dimensionalidad en la calidad del agrupamiento:

| Métrica            | Espacio Original (13 vars) | Espacio Reducido (PCA-2) |                                                                                     |
| :----------------- | :------------------------- | :----------------------- | :---------------------------------------------------------------------------------- |
| **Inercia**        | $1277.93$                  | $259.51$                 | Reducción natural debido a la menor dimensionalidad.                                |
| **Silhouette**     | $0.285$                    | $0.561$                  | Mejora drástica. Indica clusters mucho más densos y mejor definidos.                |
| **Davies-Bouldin** | $1.39$                     | $0.597$                  | Mejora significativa. Un valor menor confirma una separación superior entre grupos. |
| **ARI**            | $0.897$                    | $0.895$                  | Fidelidad mantenida. La pérdida de información estructural es despreciable.         |

Los resultados evidencian que PCA no solo facilitó la visualización de los datos, sino que mejoró sustancialmente la calidad matemática del clustering. Al filtrar el ruido inherente a las variables menos explicativas, la estructura de los grupos se tornó más robusta y evidente en el subespacio bidimensional.

## 5. Conclusiones

La comparativa final entre los modelos permite concluir que el uso de la totalidad de las variables introduce un nivel de ruido que dificulta la separación clara de los grupos. En contraste, la proyección a un espacio bidimensional mediante PCA logra una separación mucho más nítida (Silhouette de 0.56) sin sacrificar la capacidad discriminante del modelo, manteniendo un Índice Rand Ajustado constante cercano a 0.90.

Las ventajas de aplicar PCA en este contexto son múltiples. En primer lugar, permite la eliminación de ruido, ya que las dos primeras componentes capturan la varianza estructural que define a los tipos de vino, descartando fluctuaciones menores. En segundo lugar, ofrece eficiencia computacional al reducir la complejidad del cálculo. Finalmente, habilita la visualización directa de los clusters, una tarea imposible en el espacio original de 13 dimensiones.

Se recomienda la implementación del modelo **K-Means con PCA (2 Componentes)**. Esta configuración ofrece el equilibrio óptimo entre simplicidad del modelo, interpretabilidad visual y precisión en el agrupamiento.