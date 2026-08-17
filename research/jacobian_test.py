import numpy as np
from scipy.linalg import null_space

rng = np.random.default_rng(1)

def normalize_cols(X):
    n = np.linalg.norm(X, axis=1, keepdims=True); return X/n

def make_V(d=3, seed=0):
    rng = np.random.default_rng(seed)
    A = rng.standard_normal((d,d)); V = A @ A.T + 3*np.eye(d)
    V = (V+V)/2
    w, U = np.linalg.eigh(V)
    return V, U[:, -1], w[::-1], U[:, ::-1]

def multiagent_oja_step(X, V, eta):
    n,d = X.shape
    y = V @ X.mean(axis=0)
    Xn = np.empty_like(X)
    for i in range(n):
        xi = X[i]
        proj = y - (xi @ y) * xi
        Xn[i] = xi + eta * proj
    return normalize_cols(Xn)

def softmax_rows(Z):
    Z = Z - Z.max(axis=1, keepdims=True)
    E = np.exp(Z); return E / E.sum(axis=1, keepdims=True)

def self_attn_step(X, V, Q, K, eta):
    n,d = X.shape
    A = softmax_rows((X @ Q.T) @ (X @ K.T).T)
    Y = A @ (X @ V.T)
    Xn = np.empty_like(X)
    for i in range(n):
        xi = X[i]; y = Y[i]
        proj = y - (xi @ y) * xi
        Xn[i] = xi + eta * proj
    return normalize_cols(Xn)

def full_spectral_radius(fun, Xstar):
    n,d = Xstar.shape
    def fflat(x):
        return fun(x.reshape(n,d)).ravel()
    x0 = Xstar.ravel()
    eps=1e-6
    N = n*d
    J = np.empty((N,N))
    for a in range(N):
        v = np.zeros(N); v[a]=1
        J[:,a] = (fflat(x0 + eps*v) - fflat(x0 - eps*v))/(2*eps)
    eig = np.linalg.eigvals(J)
    # exclude near-zero normal directions? Print all by magnitude
    return np.max(np.abs(eig)), np.sort(np.abs(eig))[-6:]

V, v1, w, U = make_V(3)
n=10; d=3
Xstar = np.tile(v1, (n,1))
Q = rng.standard_normal((3,3)); K = rng.standard_normal((3,3))
print('lambda1=', w[0])
for eta in [0.05,0.1,0.15,0.2,0.25,0.3,0.4,0.5,0.6]:
    rho_o, top_o = full_spectral_radius(lambda X: multiagent_oja_step(X, V, eta), Xstar)
    rho_s, top_s = full_spectral_radius(lambda X: self_attn_step(X, V, Q, K, eta), Xstar)
    print(f'eta={eta}: rho_oja={rho_o:.4f} top={top_o}, rho_sa={rho_s:.4f} top={top_s}')
