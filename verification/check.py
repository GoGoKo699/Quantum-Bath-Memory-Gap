"""Test the parity and cross-basis estimates independently on three qubits."""
import numpy as np

rng = np.random.default_rng(334)
D, d = 8, 3
signs = np.array([[(-1)**((x&j).bit_count()) for x in range(D)] for j in range(D)])
assert np.array_equal(signs @ signs.T,D*np.eye(D))
v = rng.normal(size=(D,d,1)) + 1j*rng.normal(size=(D,d,1))
v /= np.linalg.norm(v,axis=1,keepdims=True)
states = v @ v.conj().transpose(0,2,1)
s,U = np.linalg.eigh(states.mean(axis=0))
r = (U/s**.5) @ U.conj().T
score = sum(np.trace(a@r@a@r).real for a in states)/D**2
bias2 = np.mean([abs(np.linalg.eigvalsh(np.einsum('i,ijk->jk',z,states)/D)).sum()**2
                 for z in signs])
assert bias2 <= score+1e-12
tests = []
for b in [np.eye(2),np.array([[1,1],[1,-1]])/2**.5,np.array([[1,1],[1j,-1j]])/2**.5]:
    A = np.kron(b,np.kron(b,b))
    V = np.linalg.qr(rng.normal(size=(D,d))+1j*rng.normal(size=(D,d)))[0]
    F = sum(np.kron(np.outer(x.conj(),x),np.outer(y.conj(),y)) for x,y in zip(A.T,V))
    for G in tests:
        assert abs(np.trace(F@G)-d/D)<1e-12
    tests.append(F)
assert np.linalg.eigvalsh(sum(tests))[-1] <= 1+2*(d/D)**.5+1e-12
print('PASS')
