import numpy as np, pandas as pd
from sklearn.metrics import (silhouette_score, calinski_harabasz_score, davies_bouldin_score,
                             adjusted_rand_score, normalized_mutual_info_score)
from models import fit_predict

def metrics(X, lab, land_use):
    return {"silhouette": silhouette_score(X, lab, sample_size=5000, random_state=42),
            "calinski_harabasz": calinski_harabasz_score(X, lab),
            "davies_bouldin": davies_bouldin_score(X, lab),
            "nmi_penggunaan_lahan": normalized_mutual_info_score(land_use, lab)}

def stability(name, X, k, reps=8):
    """ARI antara hasil penuh dan hasil pada subsampel 80% (dibandingkan pada titik yang sama)."""
    full = fit_predict(name, X, k)
    out = []
    for s in range(reps):
        i = np.random.default_rng(s).choice(len(X), int(.8 * len(X)), replace=False)
        out.append(adjusted_rand_score(full[i], fit_predict(name, X[i], k, seed=s)))
    return float(np.mean(out)), float(np.std(out))
