import pandas as pd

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
    "data\\refFlat.txt",       
    sep="\t",
    header=None,
    names=cols
)

print(df.head())