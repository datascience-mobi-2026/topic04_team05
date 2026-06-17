from utils.dataset_imports import *
import numpy as np
import pandas as pd

try:
    fetch_df("df_atac_seq_with_genomic_regions")
except:
    ###Jans version der annotierten atac-Daten importieren

    df_gene_annotation = fetch_df("df_gene_annotation")
    df_atac_seq = fetch_df("df_atac_seq_new_blacklist")

    # Funktion, um Chromosomenangaben aus beiden Dataframes anzugleichen
    def clean_chrom(chrom_val): 
        c = str(chrom_val).strip() 
        if c.isdigit() or c in ['X', 'Y', 'MT', 'M']: 
            return f"chr{c}"
        return c

    fast_lookup = {}
    for (gen, chrom), group in df_gene_annotation.groupby(['gene_symbol', 'chrom']):
        clean_gen_key = str(gen).strip().upper()  
        clean_chrom_key = clean_chrom(chrom)
        
        key = (clean_gen_key, clean_chrom_key)
        
        fast_lookup[key] = {
            'starts': group['txStart'].values,
            'ends': group['txEnd'].values,
            'exon_Starts': str(group['exonStarts'].iloc[0]),
            'exon_Ends': str(group['exonEnds'].iloc[0]),
        }

    df_atac_seq_genomic_region = df_atac_seq.copy()

    def genomic_region_calculation(Atac):
        summit = Atac['Summit']
        gene_string = Atac['genes.within.100Kb']
        chrom = clean_chrom(Atac['chrom']) 
        
        if pd.isna(gene_string) or str(gene_string).strip() == '':
            return "intergenic"
        
        gene_list = [g.strip().upper() for g in str(gene_string).split(',')]

        all_starts = []
        all_ends = []
        all_exon_starts = []
        all_exon_ends = []
        
        for gen in gene_list:
            key = (gen, chrom)
            if key in fast_lookup:
                all_starts.append(fast_lookup[key]['starts'].min())
                all_ends.append(fast_lookup[key]['ends'].max())
                all_exon_starts.append(fast_lookup[key]['exon_Starts'])
                all_exon_ends.append(fast_lookup[key]['exon_Ends'])
                
        if not all_starts:
            return np.nan 

        for x in range(len(all_starts)): 
            s = all_starts[x]
            e = all_ends[x]
            
            # Liegt der Peak im Genbereich?
            if (s <= summit <= e) or (e <= summit <= s):
                raw_starts = all_exon_starts[x]
                raw_ends = all_exon_ends[x]
                
                current_exon_starts = [int(i) for i in raw_starts.split(',') if i.strip().isdigit()]
                current_exon_ends = [int(i) for i in raw_ends.split(',') if i.strip().isdigit()]
                
                # Jetzt gehen wir sauber die Exon-Grenzwerte durch
                for i in range(len(current_exon_ends)):
                    ee = current_exon_ends[i]
                    es = current_exon_starts[i]
                    if (es <= summit <= ee) or (ee <= summit <= es): 
                        return "exon"
                
                # Wenn kein Exon getroffen wurde, aber das Gen gematched hat -> Intron
                return "intron"
                
        return "intergenic"
    genomic_regions = df_atac_seq_genomic_region.apply(
        genomic_region_calculation,
        axis=1
    )

    df_atac_seq_genomic_region.insert(
        loc=8,
        column="genomic_region",
        value=genomic_regions
    )

    save_df(df_atac_seq_genomic_region, "df_atac_seq_with_genomic_regions")

    ##
    #Erstelle einen df, der nur die Celltypes enthält, die sowohl in ATAC als auch RNA seq enthalten sind
    ##
    df_atac_seq_genomic_region_metadata = df_atac_seq_genomic_region.loc[:, df_atac_seq_genomic_region.columns[0:9]]

    cell_names_in_atac_and_rna_seq = fetch_cell_list("cell_names_in_rna_and_atac_seq")

    df_atac_seq_genomic_region_cell_columns = df_atac_seq_genomic_region.loc[:, df_atac_seq_genomic_region.columns.isin(cell_names_in_atac_and_rna_seq)]

    df_atac_seq_genomic_region_restricted = pd.concat([df_atac_seq_genomic_region_metadata, df_atac_seq_genomic_region_cell_columns], axis=1)

    save_df(df_atac_seq_genomic_region_restricted, "df_atac_seq_with_genomic_regions_filtered")

##
#Create RNA and ATAC-seq df's that only contain genes both df's share
##

try:
    fetch_df("df_atac_seq_filtered_and_exploded")
except:

    #Import
    df_atac_seq = fetch_df("df_atac_seq_with_genomic_regions_filtered.csv")
    df_atac_seq_proper_index = df_atac_seq.set_index("ImmGenATAC1219.peakID")

    #Filter for any genes and explode gene lists
    df_atac_seq_with_genes = df_atac_seq_proper_index[df_atac_seq_proper_index["genes.within.100Kb"].isna() == False]

    df_atac_seq_with_genes["genes.within.100Kb"].unique()

    df_atac_seq_with_genes["genes.within.100Kb"] = (
        df_atac_seq_with_genes["genes.within.100Kb"]
        .str.split(",")
    )

    df_atac_seq_exploded = (
        df_atac_seq_with_genes
        .explode("genes.within.100Kb")
    )

    df_atac_seq_exploded["genes.within.100Kb"] = (
        df_atac_seq_exploded["genes.within.100Kb"]
        .str.strip()
    )

    df_atac_seq_exploded = (
        df_atac_seq_exploded
        .set_index("genes.within.100Kb", append=True)
    )

    df_atac_seq_exploded.index.names = ["peak", "gene"]

    # Import RNA-seq
    df_rna_seq = fetch_df("df_rna_seq")
    df_rna_seq =df_rna_seq.set_index("Unnamed: 0")
    df_rna_seq.index.names = ["gene"]

    # Filter both dfs

    df_atac_seq_exploded = df_atac_seq_exploded[
        df_atac_seq_exploded.index.get_level_values("gene").isin(df_rna_seq.index)
    ]
    df_rna_seq_only_genes_in_atac_seq = df_rna_seq[
        df_rna_seq.index.isin(df_atac_seq_exploded.index.get_level_values("gene"))]

    # Save them

    save_df(df_atac_seq_exploded, "df_atac_seq_filtered_and_exploded", write_index=True)
    save_df(df_rna_seq_only_genes_in_atac_seq, "df_rna_seq_only_genes_in_atac_seq", write_index=True)




