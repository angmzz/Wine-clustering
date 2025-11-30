from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import pandas as pd

def ScaleData(data):
    """
    Escala los datos utilizando StandardScaler.
    
    Args:
        data (pd.DataFrame): Datos a escalar.
        
    Returns:
        pd.DataFrame: Datos escalados con los mismos nombres de columnas.
    """
    scaler = StandardScaler()
    scaledData = scaler.fit_transform(data)
    return pd.DataFrame(scaledData, columns=data.columns)

def PerformPCA(data, nComponents=None):
    """
    Ejecuta PCA sobre los datos.
    
    Args:
        data (pd.DataFrame): Datos escalados.
        nComponents (int or float, optional): Número de componentes o varianza a explicar.
        
    Returns:
        pcaData (pd.DataFrame): Datos transformados al espacio de componentes principales.
        pcaModel (PCA): Objeto del modelo PCA entrenado.
    """
    pcaModel = PCA(n_components=nComponents)
    pcaData = pcaModel.fit_transform(data)
    
    numCols = pcaData.shape[1]
    colNames = [f'PC{i+1}' for i in range(numCols)]
    
    return pd.DataFrame(pcaData, columns=colNames), pcaModel
