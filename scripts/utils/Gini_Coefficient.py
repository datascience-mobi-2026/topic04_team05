import numpy as np
import pandas as pd

def gini(matrix):
    """
    Berechnet exakt den Gini-Koeffizienten nach der ImmGen-Paper-Formel.
    Unterstützt im Gegensatz zur Standard-Formel auch log-transformierte 
    und negative Werte fehlerfrei.
    
    Akzeptiert sowohl NumPy-Arrays als auch Pandas DataFrames.
    Automatische Filterung: Wenn ein DataFrame übergeben wird, werden 
    nicht-numerische Metadaten-Spalten (wie Strings/Chromosomen) ignoriert.
    """
    # Falls ein Pandas DataFrame übergeben wird, wandeln wir ihn intern um
    if isinstance(matrix, pd.DataFrame):
        # Wähle automatisch nur Spalten mit Zahlen (float/int) aus
        matrix_numeric = matrix.select_dtypes(include=[np.number]).values
    else:
        matrix_numeric = np.asarray(matrix)
        
    n = matrix_numeric.shape[1]
    
    # 1. Paarweise absolute Differenzen berechnen via Broadcasting
    # Das Ergebnis ist eine 3D-Matrix der Form (Peaks, Zelltypen, Zelltypen)
    pairwise_diffs = np.abs(matrix_numeric[:, :, None] - matrix_numeric[:, None, :])
    
    # 2. Den Zähler berechnen: Summe über beide Zelltyp-Achsen (Achse 1 and 2)
    numerator = np.sum(pairwise_diffs, axis=(1, 2))
    
    # 3. Den Nenner berechnen: 2 * n * Summe(x_i)
    denominator = 2 * n * np.sum(matrix_numeric, axis=1)
    
    # 4. Division durch 0 abfangen
    gini_coefficients = np.divide(numerator, denominator, out=np.zeros_like(numerator), where=denominator!=0)
    
    return gini_coefficients