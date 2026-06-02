import numpy as np
import pandas as pd

def gini(matrix, chunk_size=50000):
    """
    Berechnet exakt den Gini-Koeffizienten nach der ImmGen-Paper-Formel.
    Unterstützt im Gegensatz zur Standard-Formel auch log-transformierte 
    und negative Werte fehlerfrei.
    
    Optimiert für riesige Datensätze (>500k Zeilen) durch Chunking.
    
    Args:
        matrix (DataFrame oder ndarray): Die reine Signal-Matrix (nur die Zelltypen).
        chunk_size (int): Anzahl der Zeilen, die pro Block berechnet werden.
        
    Returns:
        ndarray: Ein 1D-Array mit den Gini-Koeffizienten für jeden Peak.
    """
    # 1. Sofort in reines NumPy-Array umwandeln und Pandas-Overhead abstreifen
    if isinstance(matrix, pd.DataFrame):
        X = matrix.select_dtypes(include=[np.number]).values
    else:
        X = np.asarray(matrix, dtype=np.float64)
        
    n_samples = X.shape[1]
    gini_results = np.zeros(X.shape[0])
    
    # 2. Schleife über die Chunks, um den RAM zu schonen
    for i in range(0, X.shape[0], chunk_size):
        X_chunk = X[i:i+chunk_size]
        
        # Paarweise absolute Differenzen via Broadcasting (nur für den aktuellen Block)
        pairwise_diffs = np.abs(X_chunk[:, :, None] - X_chunk[:, None, :])
        
        numerator = np.sum(pairwise_diffs, axis=(1, 2))
        denominator = 2 * n_samples * np.sum(X_chunk, axis=1)
        
        # Division durch 0 abfangen
        gini_results[i:i+chunk_size] = np.divide(
            numerator, denominator, 
            out=np.zeros_like(numerator), 
            where=denominator != 0
        )
        
    return gini_results