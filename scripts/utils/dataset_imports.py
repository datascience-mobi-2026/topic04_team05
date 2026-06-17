from pathlib import Path
from typing import Iterable

import pandas as pd

def find_project_root(start: Path) -> Path: #suchen, bis ich den Ordner mit dem Unterordner "data" finde, der die Daten enthält
    """
    Walk upward from `start` until the project directory containing `data` is found.
    """
    path = start.resolve()
    while not (path / "data").exists():
        if path.parent == path:
            raise RuntimeError("Could not find the project root containing the 'data' directory.")
        path = path.parent
    return path

ROOT = find_project_root(Path(__file__).parent)

root_data = Path(ROOT / "data")
root_data_raw = Path(root_data / "raw")
root_data_processed = Path(root_data / "processed")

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

def load_datasets(
    gene_annotation: bool = True,
    rna_seq: bool = True,
    atac_seq: bool = True,
    atac_qc: bool = True,
    motif_data: bool = True,
) -> list[pd.DataFrame]:
    """
    Load the selected datasets and return them as a list of dataframes.

    The order of the returned dataframes matches the order of the boolean flags.
    Disabled datasets are skipped entirely.
    """
    datasets: list[pd.DataFrame] = []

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

def save_df(df: pd.DataFrame, name: str, subfolder: str | None = None, path: Path | None = None, write_index: bool = False) -> None:
    """
    Save a dataframe as a CSV file.

    If `path` is given, it is used directly. Otherwise the file is saved to
    `data/processed/<name>.csv` by default, or to `data/<subfolder>/<name>.csv`
    when `subfolder` is provided.
    """
    if path is None:
        if subfolder is not None:
            path = Path(root_data / subfolder / name)
        else:
            path = Path(root_data_processed / name)
    path = path.with_suffix(".csv")
    path.parent.mkdir(parents=True, exist_ok=True)
    matching_file_path = next(root_data.rglob(path.name), None)

    try:
        if matching_file_path is not None:
            raise FileExistsError(
                f"A file named '{path.name}' already exists at '{matching_file_path}'. "
                "Choose a different name or target path."
            )
    except FileExistsError as e:
        print(e)
        return None
    
    df.to_csv(path, index=write_index)

def fetch_df(name: str, root_dir: Path | None = None) -> pd.DataFrame:
    """
    Load a CSV file into a dataframe by searching for its filename recursively.

    The search starts in `root_dir`, which defaults to the project's `data`
    directory.
    """
    if root_dir is None:
        root_dir = root_data
    file_name = Path(name)
    file_name = file_name.with_suffix(".csv")
    path = next(root_dir.rglob(file_name.name), None)

    if path is None:
        raise FileNotFoundError(
            f"Could not find '{file_name.name}' in '{root_dir}' or any of its subfolders."
        )
    
    return pd.read_csv(path)

def save_cell_list(
    cell_name_list: Iterable[str],
    name: str,
    subfolder: str | None = "cell_lists",
    path: Path | None = None,
) -> None:
    """
    Save a collection of cell names as a one-column CSV named `cell_names`.

    By default, cell lists are stored in `data/cell_lists`.
    """
    df_to_save = pd.DataFrame({"cell_names": list(cell_name_list)})
    save_df(df_to_save, name=name, subfolder=subfolder, path=path)


def fetch_cell_list(name: str, root_dir: Path | None = None) -> set:
    """
    Load a saved cell-name list and return it as a set.

    The CSV must contain exactly one column named `cell_names`.
    """
    df_list = fetch_df(name=name, root_dir=root_dir)
    if len(df_list.columns) != 1 or df_list.columns[0] != "cell_names":
        raise TypeError(
            f"'{name}' is not a valid cell list file. Expected exactly one column named 'cell_names'."
        )
    cell_set = set(df_list.iloc[:, 0])
    return cell_set






# Testing
if __name__ == "__main__":
    df_gene_annotation, df_rna_seq, df_atac_seq, df_atac_qc, df_motif_data = load_datasets()
    for dataset in [df_gene_annotation, df_rna_seq, df_atac_seq, df_atac_qc, df_motif_data]:
        print(dataset.shape)
    for pair in [[df_gene_annotation, "df_gene_annotation"], 
                 [df_rna_seq, "df_rna_seq"], 
                 [df_atac_seq, "df_atac_seq"], 
                 [df_atac_qc, "df_atac_qc"], 
                 [df_motif_data, "df_motif_data"]]:
        save_df(df=pair[0], name=pair[1])
    df_atac_seq = fetch_df("df_atac_seq")
    print(df_atac_seq.head())
