from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score, adjusted_rand_score

def RunKMeans(data, k):
    """
    Ejecuta el algoritmo K-Means.
    
    Args:
        data (pd.DataFrame): Datos para agrupar.
        k (int): Número de clusters.
        
    Returns:
        model (KMeans): Modelo K-Means entrenado.
    """
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    model.fit(data)
    return model

def CalculateMetrics(model, data):
    """
    Calcula métricas de evaluación para el clustering.
    
    Args:
        model (KMeans): Modelo entrenado.
        data (pd.DataFrame): Datos utilizados para el entrenamiento.
        
    Returns:
        inertia (float): Suma de distancias al cuadrado al centro del cluster más cercano.
        silhouette (float): Coeficiente de silueta medio.
    """
    inertia = model.inertia_
    silhouette = silhouette_score(data, model.labels_)
    return inertia, silhouette

def CalculateClusteringMetrics(model, data, trueLabels=None):
    """
    Calcula métricas avanzadas: DBI, CHI, ARI.
    
    Args:
        model (KMeans): Modelo entrenado.
        data (pd.DataFrame): Datos utilizados.
        trueLabels (array-like, optional): Etiquetas reales para ARI.
        
    Returns:
        dict: Diccionario con las métricas calculadas.
    """
    labels = model.labels_
    dbi = davies_bouldin_score(data, labels)
    chi = calinski_harabasz_score(data, labels)
    
    metrics = {
        "Davies-Bouldin Index": dbi,
        "Calinski-Harabasz Index": chi
    }
    
    if trueLabels is not None:
        ari = adjusted_rand_score(trueLabels, labels)
        metrics["Adjusted Rand Index"] = ari
        
    return metrics
