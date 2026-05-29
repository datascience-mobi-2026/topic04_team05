from pathlib import Path

def find_project_root(start: Path) -> Path: #suchen, bis ich den Ordner mit dem Unterordner "data" finde, der die Daten enthält
    """
    Input: __file__ folder to start with
    Output: Root which can point to /data folder
    """
    path = start.resolve()
    while not (path / "data").exists():
        if path.parent == path:
            raise RuntimeError("Projekt-Root nicht gefunden")
        path = path.parent
    return path

ROOT = find_project_root(Path(__file__).parent)

root_data = Path(ROOT / "data")
root_data_raw = Path(root_data / "raw")
root_data_processed = Path(root_data / "processed")

import pandas as pd



def load_gene_annotations(file_path: Path = root_data_raw / "refFlat.txt") -> pd.DataFrame: #separate function because of the column specification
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
   

def load_rna_seq_data(file_path: Path = root_data_raw / "mmc2.csv") -> pd.DataFrame:
    df = pd.read_csv(file_path)
    return df

def load_atac_seq_data(file_path: Path = root_data_raw / "ImmGenATAC18_AllOCRsInfo.csv") -> pd.DataFrame:
    df = pd.read_csv(file_path)
    return df

def load_atac_QC_data(file_path: Path = root_data_raw / "mmc1.xlsx") -> pd.DataFrame:
    df = pd.read_excel(file_path)
    return df

def load_motif_data(file_path: Path = root_data_raw / "ImmGenATAC18_AllTFmotifsInOCRs.txt") -> pd.DataFrame:
    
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

def save_df(df: pd.DataFrame, name: str, subfolder: str | None = None, path: Path | None = None) -> None:
    """
    Saves the dataframe with the specified name.
    Default save location is /data/processed.
    The subfolder within /data/ can be specified via 'subfolder'.
    Save location can be specified via the 'path' as an ABSOLUTE path, be mindful of the current root though!
    """
    if path is None: #use standard path
        if subfolder is not None: #
            path = Path(root_data / subfolder / name)
        else:
            path = Path(root_data_processed / name)
    path = path.with_suffix(".csv") #ensure proper suffix
    path.parent.mkdir(parents=True, exist_ok=True)
    matching_file_path = next(root_data.rglob(path.name), None) #check if file already exists
    if matching_file_path is not None:
        raise FileExistsError(f"File with specified name already exists at {matching_file_path}")

    df.to_csv(path, index=False)

def fetch_df(name: str, root_dir: Path | None = None) -> pd.DataFrame:
    """
    Returns the specified .csv file as a df.
    Recursively searches the entire root_dir for the first occurence of the filename.
    Standard root_dir is /data/ Other root files can be specified
    """
    if root_dir is None:
        root_dir = root_data
    file_name = Path(name)
    file_name = file_name.with_suffix(".csv")
    path = next(root_dir.rglob(file_name.name), None) #name.name because of pathlib shenenigans

    if path is None: #file not found
        raise FileNotFoundError(f"No file with the name {file_name} in {root_dir} or its subfolders")
    
    return pd.read_csv(path)

# Testing
if __name__ == "__main__":
    df_gene_annotation, df_rna_seq, df_atac_seq, df_atac_qc, df_motif_data = load_datasets()
    for dataset in [df_gene_annotation, df_rna_seq, df_atac_seq, df_atac_qc, df_motif_data]:
        print(dataset.shape)
    for pair in [[df_gene_annotation, "df_gene_annotation"], [df_rna_seq, "df_rna_seq"], [df_atac_seq, "df_atac_seq"], [df_atac_qc, "df_atac_qc"], [df_motif_data, "df_motif_data"]]:
        save_df(df=pair[0], name=pair[1])
    df_atac_seq = fetch_df("df_atac_seq")
    print(df_atac_seq.head())