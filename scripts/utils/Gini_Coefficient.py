import numpy as np
def gini(matrix):
    """
    Berechnet exakt den Gini-Koeffizienten nach der ImmGen-Paper-Formel.
    Unterstützt im Gegensatz zur Standard-Formel auch log-transformierte 
    und negative Werte fehlerfrei.
    
    Erwartet eine Matrix der Form (Peaks, Zelltypen).
    """
    n = matrix.shape[1]
    
    # 1. Paarweise absolute Differenzen berechnen via Broadcasting
    # matrix[:, :, None] erzeugt eine Achse zum Vergleichen
    # matrix[:, None, :] erzeugt die Gegenachse
    # Das Ergebnis ist eine 3D-Matrix der Form (Peaks, Zelltypen, Zelltypen)
    pairwise_diffs = np.abs(matrix[:, :, None] - matrix[:, None, :])
    
    # 2. Den Zähler berechnen: Summe über beide Zelltyp-Achsen (Achse 1 und 2)
    numerator = np.sum(pairwise_diffs, axis=(1, 2))
    
    # 3. Den Nenner berechnen: 2 * n * Summe(x_i)
    denominator = 2 * n * np.sum(matrix, axis=1)
    
    # 4. Division durch 0 abfangen
    gini = np.divide(numerator, denominator, out=np.zeros_like(numerator), where=denominator!=0)
    
    return gini

