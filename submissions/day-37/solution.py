import numpy as np

def analyze_scores(values):
    a=np.array(values)
    if a.size==0: raise ValueError("Scores cannot be empty")
    return {"mean":np.mean(a),"median":np.median(a),"minimum":np.min(a),"maximum":np.max(a),"passing":a[a>=50],"shape":a.shape}
