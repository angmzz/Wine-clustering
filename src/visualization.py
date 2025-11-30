import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Configuración estética global
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

def PlotElbowMethod(inertias):
    """
    Grafica la curva del codo (Inercia vs K).
    
    Args:
        inertias (dict): Diccionario donde la clave es k y el valor es la inercia.
    """
    plt.figure()
    plt.plot(list(inertias.keys()), list(inertias.values()), 'bo-', markersize=8, linewidth=2)
    plt.xlabel('Número de Clusters (k)', fontsize=12)
    plt.ylabel('Inercia', fontsize=12)
    plt.title('Método del Codo: Inercia vs k', fontsize=14)
    plt.grid(True)
    plt.show()

def PlotSilhouette(silhouettes):
    """
    Grafica los puntajes de silueta para diferentes k.
    
    Args:
        silhouettes (dict): Diccionario donde la clave es k y el valor es el silhouette score.
    """
    plt.figure()
    plt.bar(list(silhouettes.keys()), list(silhouettes.values()), color='teal', alpha=0.7)
    plt.xlabel('Número de Clusters (k)', fontsize=12)
    plt.ylabel('Silhouette Score', fontsize=12)
    plt.title('Análisis de Silueta', fontsize=14)
    plt.ylim(0, 1)
    plt.show()

def PlotExplainedVariance(pcaModel):
    """
    Grafica la varianza explicada acumulada y por componente.
    
    Args:
        pcaModel (PCA): Modelo PCA entrenado.
    """
    plt.figure()
    explainedVariance = pcaModel.explained_variance_ratio_
    cumulativeVariance = np.cumsum(explainedVariance)
    
    indices = range(1, len(explainedVariance) + 1)
    
    plt.bar(indices, explainedVariance, alpha=0.5, align='center', label='Varianza Individual', color='skyblue')
    plt.step(indices, cumulativeVariance, where='mid', label='Varianza Acumulada', color='red', linewidth=2)
    
    plt.ylabel('Ratio de Varianza Explicada', fontsize=12)
    plt.xlabel('Componentes Principales', fontsize=12)
    plt.title('Varianza Explicada por PCA', fontsize=14)
    plt.legend(loc='best')
    plt.grid(True)
    plt.show()

def PlotClusters2D(data, labels, title="Clusters Visualizados"):
    """
    Grafica un scatterplot 2D de los clusters.
    
    Args:
        data (pd.DataFrame): Datos de las 2 primeras componentes principales.
        labels (array): Etiquetas de cluster asignadas.
        title (str): Título del gráfico.
    """
    plt.figure(figsize=(10, 8))
    sns.scatterplot(x=data.iloc[:, 0], y=data.iloc[:, 1], hue=labels, palette='viridis', s=100, alpha=0.8, edgecolor='k')
    plt.title(title, fontsize=15)
    plt.xlabel(data.columns[0])
    plt.ylabel(data.columns[1])
    plt.legend(title='Cluster')
    plt.show()

def PlotClusters3D(data, labels, title="Clusters Visualizados 3D"):
    """
    Grafica un scatterplot 3D de los clusters.
    
    Args:
        data (pd.DataFrame): Datos de las 3 primeras componentes principales.
        labels (array): Etiquetas de cluster asignadas.
        title (str): Título del gráfico.
    """
    from mpl_toolkits.mplot3d import Axes3D
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # Scatter plot
    scatter = ax.scatter(data.iloc[:, 0], data.iloc[:, 1], data.iloc[:, 2], 
                         c=labels, cmap='viridis', s=100, alpha=0.8, edgecolor='k')
    
    ax.set_title(title, fontsize=15)
    ax.set_xlabel(data.columns[0])
    ax.set_ylabel(data.columns[1])
    ax.set_zlabel(data.columns[2])
    
    # Legend
    legend1 = ax.legend(*scatter.legend_elements(), title="Cluster")
    ax.add_artist(legend1)
    
    plt.show()
