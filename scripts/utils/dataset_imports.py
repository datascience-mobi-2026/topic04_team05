from pathlib import Path

def find_project_root(start: Path) -> Path: #suchen, bis ich den Ordner mit dem Unterordner "data" finde, der die Daten enthält
    path = start.resolve()
    while not (path / "data").exists():
        if path.parent == path:
            raise RuntimeError("Projekt-Root nicht gefunden")
        path = path.parent
    return path

ROOT = find_project_root(Path(__file__).parent)


import pandas as pd



def load_gene_annotations(file_path: Path = ROOT / "data" / "refFlat.txt") -> pd.DataFrame: #separate function because of the column specification
    cols = [
        "gene_symbol",
        "transcript_id",
        "chrom",
        "strand",
        "txStart",
        "txEnd",
        "cdsStart",
        "cdsEnd",
        "exonCount",
        "exonStarts",
        "exonEnds",
    ]

    df = pd.read_csv(
        file_path,       
        sep="\t",
        header=None,
        names=cols
    )

    return df
   

def load_rna_seq_data(file_path: Path = ROOT / "data" / "mmc2.csv") -> pd.DataFrame:
    df = pd.read_csv(file_path)
    return df

def load_atac_seq_data(file_path: Path = ROOT / "data" / "ImmGenATAC18_AllOCRsInfo.csv") -> pd.DataFrame:
    df = pd.read_csv(file_path)
    return df

def load_atac_QC_data(file_path: Path = ROOT / "data" / "mmc1.xlsx") -> pd.DataFrame:
    df = pd.read_excel(file_path)
    return df

def load_motif_data(file_path: Path = ROOT / "data" / "ImmGenATAC18_AllTFmotifsInOCRs.txt") -> pd.DataFrame:
    
    #Dateiformatskonvertierung
    with open(file_path) as f:
        motif_names = f.readline().strip().split(";")
        motif_names = [m for m in motif_names if m]
    df = pd.read_csv(
        file_path,
        sep=r"\s+",
        skiprows=1,
        names=["peakID", "motif_index", "motif_score"]
    )
    df["motif_name"] = df["motif_index"].map(
        lambda i: motif_names[i - 1] # type: ignore (Error von PyLance ignorieren)
    )

    return df

def load_datasets(gene_annotation: bool = True, rna_seq: bool = True, atac_seq: bool = True, atac_qc: bool = True, motif_data: bool = True) -> list:
    """Lädt alle ausgewählten Datensätze und gibt sie als Liste von DataFrames zurück. Die Reihenfolge entspricht den Booleans.
    Diese Booleans können zur Auswahl der der Datensätze verwendet werden.
    Standardmäßig werden alle Datensätze geladen."""
    # Das hier drüber ist ein Docstring, der erklärt, was die Funktion macht.
    # Diesen markiert man mit drei Anführungszeichen, damit er auch über mehrere Zeilen gehen kann.
    datasets = []
    
    if gene_annotation:
        datasets.append(load_gene_annotations())
    if rna_seq:
        datasets.append(load_rna_seq_data())
    if atac_seq:
        datasets.append(load_atac_seq_data())  
    if atac_qc:
        datasets.append(load_atac_QC_data())
    if motif_data:
        datasets.append(load_motif_data())
    
    return datasets


# Testing
if __name__ == "__main__":
    df_gene_annotation, df_rna_seq, df_atac_seq, df_atac_qc, df_motif_data = load_datasets()
    for dataset in [df_gene_annotation, df_rna_seq, df_atac_seq, df_atac_qc, df_motif_data]:
        print(dataset.shape)
