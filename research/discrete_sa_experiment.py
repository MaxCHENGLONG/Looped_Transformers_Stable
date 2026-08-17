import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)

def normalize_cols(X):
    return X / np.linalg.norm(X, axis=1, keepdims=True)

def make_V(d=3, seed=0):
    rng = np.random.default_rng(seed)
    A = rng.standard_normal((d,d)); V = A @ A.T + 3*np.eye(d)
    V = (V+V)/2
    w, U = np.linalg.eigh(V)
    return V, U[:, -1], w[::-1], U[:, ::-1]

def softmax_rows(Z):
    Z = Z - Z.max(axis=1, keepdims=True)
    E = np.exp(Z); return E / E.sum(axis=1, keepdims=True)

def self_attn_map(X, V, Q, K, eta):
    n,d = X.shape
    A = softmax_rows((X @ Q.T) @ (X @ K.T).T)
    Y = A @ (X @ V.T)
    Xn = np.empty_like(X)
    for i in range(n):
        xi = X[i]; y = Y[i]
        proj = y - (xi @ y) * xi
        Xn[i] = xi + eta * proj
    return normalize_cols(Xn), A

def dist_to_subspace(X, v):
    # max angle to +/- v
    c = np.abs(X @ v)
    c = np.clip(c, -1, 1)
    return np.max(np.arccos(c))

V, v1, w, U = make_V(3, seed=0)
n, d = 10, 3
Q = rng.standard_normal((d,d)); K = rng.standard_normal((d,d))
X0 = normalize_cols(rng.standard_normal((n,d)))
l1 = w[0]
eta_star = 2.0/l1

fig, axes = plt.subplots(1, 2, figsize=(10,4))
for eta in [0.05, 0.1, 0.2, 0.3, 0.32, 0.4, 0.6]:
    X = X0.copy(); dists=[]
    for t in range(300):
        X, A = self_attn_map(X, V, Q, K, eta)
        dists.append(dist_to_subspace(X, v1))
    axes[0].semilogy(dists, label=f'eta={eta}')
axes[0].axvline(1, color='gray', ls='--', alpha=0.5)
axes[0].set_xlabel('iteration k'); axes[0].set_ylabel('max angular error to $v_1$')
axes[0].set_title('Discrete self-attention: convergence to consensus $v_1$')
axes[0].legend(fontsize=8); axes[0].grid(True, alpha=0.3)

# predicted spectral radius vs observed contraction rate (from errors)
def obs_rate(dists):
    d = np.array(dists[20:])
    mask = d[:-1] > 1e-14
    ratios = d[1:][mask] / d[:-1][mask]
    return np.median(ratios[-30:]) if len(ratios)>0 else np.nan

etas = np.linspace(0.01, 0.5, 30)
rho_pred = [max(abs(1-e*l1), abs(1-e*(l1-w[1])), abs(1-e*(l1-w[2]))) for e in etas]
rho_obs=[]
for eta in etas:
    X = X0.copy(); dists=[]
    for t in range(400):
        X, A = self_attn_map(X, V, Q, K, eta)
        dists.append(dist_to_subspace(X, v1))
    rho_obs.append(obs_rate(dists))
axes[1].plot(etas, rho_pred, label='predicted $\\rho(I+\\eta J)$')
axes[1].plot(etas, rho_obs, 'o', ms=4, label='observed rate')
axes[1].axhline(1, color='k', ls='--'); axes[1].axvline(eta_star, color='r', ls=':', label=f'$\\eta^*=2/\\lambda_1={eta_star:.3f}$')
axes[1].set_xlabel('step size $\\eta$'); axes[1].set_ylabel('contraction rate')
axes[1].set_title('Predicted vs observed local contraction rate')
axes[1].legend(fontsize=8); axes[1].grid(True, alpha=0.3)
plt.tight_layout(); plt.savefig('research/discrete_sa_stability.png', dpi=150)
print('saved research/discrete_sa_stability.png')
print('eta* =', eta_star)
