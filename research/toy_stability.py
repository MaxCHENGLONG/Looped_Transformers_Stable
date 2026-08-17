import numpy as np
from scipy.linalg import eig, svd

rng = np.random.default_rng(0)

def normalize_cols(X):
    return X / np.linalg.norm(X, axis=1, keepdims=True)

def make_V(d=3, seed=0):
    rng = np.random.default_rng(seed)
    A = rng.standard_normal((d,d)); V = A @ A.T + 3*np.eye(d)  # symmetric PD
    V = (V + V.T)/2
    w, U = np.linalg.eigh(V)
    return V, U[:, -1], w[::-1], U[:, ::-1]  # principal last

def multiagent_oja_step(X, V, eta):
    n,d = X.shape
    m = X.mean(axis=0)
    Y = V @ m
    Xn = np.empty_like(X)
    for i in range(n):
        xi = X[i]
        proj = Y - (xi @ Y) * xi
        Xn[i] = xi + eta * proj
    return normalize_cols(Xn)

def softmax_rows(Z):
    Z = Z - Z.max(axis=1, keepdims=True)
    E = np.exp(Z)
    return E / E.sum(axis=1, keepdims=True)

def self_attn_step(X, V, Q, K, eta, beta=1.0):
    n,d = X.shape
    Z = beta * (X @ Q.T) @ (X @ K.T).T
    A = softmax_rows(Z)
    Y = A @ (X @ V.T)  # n x d; value matrix V acts on rows? Actually V x_j: (V @ x_j).T = x_j.T V.T = x_j @ V.T
    Xn = np.empty_like(X)
    for i in range(n):
        xi = X[i]
        y = Y[i]
        proj = y - (xi @ y) * xi
        Xn[i] = xi + eta * proj
    return normalize_cols(Xn), A

def dist_to_eig(X, v):
    # max angle to v or -v
    c = np.abs(X @ v)
    return np.max(np.arccos(np.clip(c, -1, 1)))

V, v1, w_desc, U_desc = make_V(3)
Q = rng.standard_normal((3,3)); K = rng.standard_normal((3,3))
print('eigs V:', w_desc)
n = 10; d = 3
X0 = normalize_cols(rng.standard_normal((n,d)))
print('initial dist to v1 (rad):', dist_to_eig(X0, v1))

for eta in [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.5]:
    X = X0.copy()
    dists=[]
    for t in range(200):
        X = multiagent_oja_step(X, V, eta)
        dists.append(dist_to_eig(X, v1))
    print(f'Oja eta={eta}: final dist={dists[-1]:.3e}, min={min(dists):.3e}')

print('\nSelf-attention discrete:')
for eta in [0.05, 0.1, 0.15, 0.2, 0.25, 0.5]:
    X = X0.copy()
    dists=[]
    for t in range(500):
        X, A = self_attn_step(X, V, Q, K, eta)
        dists.append(dist_to_eig(X, v1))
    print(f'SA eta={eta}: final dist={dists[-1]:.3e}, min={min(dists):.3e}')
