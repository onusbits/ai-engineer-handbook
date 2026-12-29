# Topic: 2.1.2 Unsupervised ML
# Run: uv run stage-02/2.1.2-unsupervised/guest_groups.py
# Use case: group hotel guests into segments with NO labels given
# No API, no key needed. Needs: uv add scikit-learn numpy

import numpy as np
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(7)

# Three hidden guest types. We build them, but the model will not be told.
budget = rng.normal([1500, 1], [200, 0.3], (100, 2))    # low spend, short stay
business = rng.normal([5000, 2], [500, 0.5], (100, 2))  # mid spend, 2 nights
luxury = rng.normal([12000, 6], [1500, 1.0], (100, 2))  # high spend, long stay
X = np.vstack([budget, business, luxury])               # columns: spend, nights

# Scale first, because spend (thousands) would drown nights (single digits)
X_scaled = StandardScaler().fit_transform(X)

# Silhouette score = how clean the groups are (higher = cleaner).
# It may prefer k=2 here because budget and business guests are close.
# The score is a hint, not the boss: we pick k=3 because the hotel wants 3 guest types.
for k in (2, 3, 4, 5):
    labels = KMeans(n_clusters=k, n_init=10, random_state=0).fit_predict(X_scaled)
    print(f"k={k}  silhouette={silhouette_score(X_scaled, labels):.2f}")

# Use k=3 and look at the group centres in real units
km = KMeans(n_clusters=3, n_init=10, random_state=0).fit(X_scaled)
centres = StandardScaler().fit(X).inverse_transform(km.cluster_centers_)
for i, (spend, nights) in enumerate(centres):
    size = int((km.labels_ == i).sum())
    print(f"Group {i}: {size} guests, avg spend Rs {spend:.0f}, avg nights {nights:.1f}")

# PCA squeezes many columns into fewer, keeping the most variation
pca = PCA(n_components=1).fit(X_scaled)
print("PCA: 1 axis keeps", round(float(pca.explained_variance_ratio_[0]) * 100), "% of the information")
