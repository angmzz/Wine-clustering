import pandas as pd
from sklearn.datasets import load_wine

def LoadWineData():
    """
    Carga el dataset de vinos de sklearn y devuelve un DataFrame con los datos y el target.
    
    Retorna:
        df (pd.DataFrame): DataFrame con las características (features).
        target (pd.Series): Serie con las etiquetas reales (ground truth).
    """
    wineData = load_wine()
    df = pd.DataFrame(data=wineData.data, columns=wineData.feature_names)
    target = pd.Series(wineData.target, name='target')
    return df, target
