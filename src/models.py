from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.mixture import GaussianMixture

SEED = 42

def fit_predict(name, X, k, seed=SEED):
    if name == "K-Means":
        return KMeans(k, n_init=10, random_state=seed).fit_predict(X)
    if name == "Agglomerative Ward":
        return AgglomerativeClustering(k, linkage="ward").fit_predict(X)
    if name == "Gaussian Mixture":
        return GaussianMixture(k, covariance_type="diag", n_init=3, random_state=seed).fit_predict(X)
    raise ValueError(name)
