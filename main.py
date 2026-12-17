import os

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
DATA_DIR = 'data'#chatgpt is teaching me how to be smart, Iguess this is part of good organization
GENE_FILE = os.path.join(DATA_DIR, 'GSE156793_S2_Metadata_genes.txt.gz')
EXPRESSION_FILE_PATH = os.path.join(DATA_DIR, 'GSE156793_S6_gene_expression_celltype.txt.gz')

def read_in_file(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"The file {file_path} does not exist.")

    data_frame = pd.read_csv(file_path, sep=',', compression='gzip')


    # print('\n\nReading file:', file_path)
    # print('super cool stuff incoming, head, info,shape, columns as a list')
    # print(data_frame.head())
    # data_frame.info()
    # print(data_frame.shape)
    # print(data_frame.columns.tolist())

    return data_frame


gene_df = read_in_file(GENE_FILE)
expression_df = read_in_file(EXPRESSION_FILE_PATH)

print('\n\n\n\n\n' + str(gene_df["gene_id"].equals(expression_df["RowID"])))

combined_df = gene_df.merge(expression_df, left_on="gene_id", right_on="RowID", how="inner")
#its either pd.merge(df1,df2) or df1.merge(df2) type formatting, don't really matter, under hood it calls pd.merge() but I guess this way exists because it can be cleaner for multiple so since it exists i'll use it
#print('\n\nCombined DataFrame:')
# print(combined_df.head())
# combined_df.info()
# print(combined_df.shape)
# print(combined_df.columns.tolist())

print((combined_df['gene_short_name'] == 'TP53'))
gene_result = (combined_df[combined_df['gene_short_name'] == 'TP53'])
print(gene_result)

print('\n\n\n\n\n')
#print lines for the expression stuff and drop the needless metadata
expression_result = gene_result.drop(columns=['gene_id', 'RowID'])
#print out individual lines listing each expression value for the gene
for index, row in expression_result.iterrows():
    print(row)