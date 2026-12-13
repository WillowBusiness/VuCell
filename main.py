import os

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import gzip

DATA_DIR = 'data'#chatgpt is teaching me how to be smart, Iguess this is part of good organization
GENE_FILE = os.path.join(DATA_DIR, 'GSE156793_S2_Metadata_genes.txt.gz')
EXPRESSION_FILE_PATH = os.path.join(DATA_DIR, 'GSE156793_S6_gene_expression_celltype.txt.gz')

def read_in_file(file_path):
    #if file_path.endswith('.gz'):
    #    with gzip.open(file_path, 'rt') as f:
    #        return pd.read_csv(f, sep='\t')
    #else:
    #return pd.read_csv(file_path, sep='\t')
    #    return pd.read_csv(file_path, sep='\t')
    data_frame = pd.read_csv(file_path, sep='\t', compression='gzip')
    print(data_frame.head())
    data_frame.info()
    print(data_frame.describe())
    print(data_frame.columns)
    print(data_frame.shape)
    print(data_frame.isnull().sum())
    print(data_frame.dtypes)
    print(data_frame.memory_usage())
    print(data_frame.head())
    print(data_frame.tail())
    print(data_frame.columns.tolist())
    print(data_frame.nunique())
    print(data_frame.duplicated().sum())
    print(data_frame.memory_usage(deep=True))
    return data_frame


read_in_file(GENE_FILE)
read_in_file(EXPRESSION_FILE_PATH)

