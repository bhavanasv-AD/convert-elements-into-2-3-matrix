import numpy as np
import pandas as pd
s=pd.Series([10,np.nan,30,np.nan,50])
print("original series:\n",s)
print("\n1.find nan:\n",s.isna())
print("total nan:\n",s.isna().sum())
print("\n2.drop Nan(dropna):\n",s.dropna())
print("\n3.fill with 0(fillna):\n",s.fillna(0))
print("\n4.forward fill(ffill):\n",s.ffill())
print("\n5.backward fill(bfill):\n",s.bfill())
print("\n6.meanfill:\n",s.fillna(s.mean()))


