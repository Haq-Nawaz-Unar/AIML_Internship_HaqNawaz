import numpy as np
import pandas as pd
RANGES={'G1':(0,20),'G2':(0,20),'G3':(0,20),'Medu':(0,4),'Fedu':(0,4),'age':(15,22)}
def clean_data(df):
    out=df.copy().drop_duplicates().reset_index(drop=True)
    for c,(lo,hi) in RANGES.items():
        if c in out: out.loc[~out[c].between(lo,hi),c]=np.nan
    for c in out.select_dtypes(include=np.number):
        if out[c].isna().any(): out[c]=out[c].fillna(out[c].median())
    for c in out.select_dtypes(exclude=np.number):
        if out[c].isna().any():
            m=out[c].mode()
            if len(m): out[c]=out[c].fillna(m.iloc[0])
    return out
