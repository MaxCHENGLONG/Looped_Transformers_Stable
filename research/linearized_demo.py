import numpy as np

rng = np.random.default_rng(0)

def lti_iterate(P, Q, e, z0, K):
    z = z0.copy()
    traj = [z.copy()]
    for _ in range(K):
        z = P @ z + Q @ e
        traj.append(z.copy())
    return np.array(traj)

# Example: stable P
d = 3
A = rng.standard_normal((d,d))
P = A / (np.linalg.norm(A, 2) * 2)   # spectral norm ~0.5 < 1
Q = rng.standard_normal((d,d))
e = rng.standard_normal(d)
z0 = rng.standard_normal(d)
K = 30

traj = lti_iterate(P, Q, e, z0, K)
z_inf = np.linalg.solve(np.eye(d) - P, Q @ e)
pred = z_inf + np.linalg.matrix_power(P, 0).T  # placeholder
pred_traj = np.array([np.linalg.matrix_power(P,k) @ (z0 - z_inf) + z_inf for k in range(K+1)])

err_actual = np.linalg.norm(traj - z_inf, axis=1)
err_pred = np.linalg.norm(pred_traj - z_inf, axis=1)
print('rho(P)=', np.max(np.abs(np.linalg.eigvals(P))))
print('final actual vs predicted:', traj[-1], pred_traj[-1])
print('max |actual-pred| over trajectory:', np.max(np.linalg.norm(traj-pred_traj, axis=1)))
print('rate ratio actual/pred at k=1,10:', err_actual[1]/err_actual[0], err_actual[10]/err_actual[9])

# Compare Neumann sum formula (L2)
def neumann_sum(k):
    S = np.zeros_like(P)
    for j in range(k):
        S = S + np.linalg.matrix_power(P, j)
    return np.linalg.matrix_power(P, k) @ z0 + S @ (Q @ e)

neumann = np.array([neumann_sum(k) for k in range(K+1)])
print('max |actual-neumann|:', np.max(np.linalg.norm(traj-neumann, axis=1)))
