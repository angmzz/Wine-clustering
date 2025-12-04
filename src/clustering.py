from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score, adjusted_rand_score, confusion_matrix
from scipy.optimize import linear_sum_assignment
import numpy as np
from src.processing import PerformPCA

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

def AlignClusterLabels(labels, trueLabels):
    """
    Alinea las etiquetas de los clusters para la visualización.
    
    Args:
        labels (array): Etiquetas predichas.
        trueLabels (array): Etiquetas reales (referencia).
        
    Returns:
        aligned_labels (array): Etiquetas reordenadas.
    """
    cm = confusion_matrix(trueLabels, labels)

    row_ind, col_ind = linear_sum_assignment(-cm)
    
    replacement_map = {col: row for row, col in zip(row_ind, col_ind)}
    
    aligned_labels = np.array([replacement_map[l] for l in labels])
    
    return aligned_labels

def AnalyzePCARange(data, n_components_range, k=3, trueLabels=None):
    """
    Realiza análisis de PCA para un rango de componentes y calcula métricas de clustering.
    
    Args:
        data (pd.DataFrame): Datos escalados originales.
        n_components_range (range or list): Rango de componentes a evaluar.
        k (int): Número de clusters para K-Means.
        trueLabels (array-like, optional): Etiquetas reales para ARI.
        
    Returns:
        results (list): Lista de diccionarios con las métricas.
        models (dict): Diccionario de modelos K-Means entrenados por n_components.
        pcas (dict): Diccionario de datos transformados por PCA por n_components.
    """
    results = []
    models = {}
    pcas = {}
    
    for n in n_components_range:
        # PCA
        pca_data, pca_model = PerformPCA(data, nComponents=n)
        pcas[n] = pca_data
        
        # K-Means
        kmeans_pca = RunKMeans(pca_data, k=k)
        
        # Alinear etiquetas
        if trueLabels is not None:
            aligned_labels = AlignClusterLabels(kmeans_pca.labels_, trueLabels)
            kmeans_pca.labels_ = aligned_labels
            
        models[n] = kmeans_pca
        
        # Métricas
        inertia, silhouette = CalculateMetrics(kmeans_pca, pca_data)
        advanced_metrics = CalculateClusteringMetrics(kmeans_pca, pca_data, trueLabels=trueLabels)
        
        results.append({
            'Model': f'PCA-{n}',
            'Components': n,
            'Inertia': inertia,
            'Silhouette': silhouette,
            **advanced_metrics
        })
        
    return results, models, pcas
