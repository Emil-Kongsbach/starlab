import numpy as np
from scipy.optimize import linear_sum_assignment

class MIMO:
    def __init__(self,G):
        self.G = np.asarray(G)
        self.N = len(G)
        self.RGA = self.compute_RGA()      # runs now
        self.NRGA = self.compute_NRGA()    # runs now, uses self.RGA
        self.Theta = self.compute_Theta()

    def compute_RGA(self):
        G = self.G
        RGA = G * np.linalg.inv(G).T
        return RGA
    
    def compute_NRGA(self):
        RGA = self.RGA
        N=self.N
        Phi=np.full((N,N),np.nan)
        for i in range(N):
            for j in range(N):
                lam=RGA[i,j]
                if lam <= 0:
                    phi_ij=0
                elif 0 < lam <= 1:
                    phi_ij=lam
                else:
                    phi_ij=np.exp((1-lam)/4)
                Phi[i,j]=phi_ij
        return Phi
    
    # treated NRGA
    def compute_Theta(self):
        N=self.N
        NRGA = self.NRGA
        # max value
        row, col = np.unravel_index(np.argmax(NRGA), NRGA.shape) 
        alpha=NRGA[row, col]

        Theta=alpha-NRGA

        # compute beta (to peanalize elements with 0 value elements)
        beta=NRGA.sum()

        for i in range(N):
                for j in range(N):
                    # almost equal to zero. Plus tolerance
                    if abs(NRGA[i, j]) < 1e-6:
                            # Add penalty
                            Theta[i,j]=Theta[i,j]+beta
        return Theta
    
    def pair(self, silent=False):
        Theta=self.Theta
        NRGA=self.NRGA
        y, u = linear_sum_assignment(Theta)
        self.NI = self.niederlinski(y, u)

        if not silent:
            for i, j in zip(y, u):
                print(f"y{i+1} - u{j+1}   phi = {NRGA[i, j]:.2f}")
            print(f"Niederlinski index NI = {self.NI:.4f}")
            if self.NI <= 0:
                print("Warning: NI <= 0, pairing is not decentralized integral controllable (DIC)")
        return y, u

    def niederlinski(self, y, u):
        # Reorder G so the selected pairs lie on the diagonal
        Gp = self.G[np.ix_(y, u)]
        # NI = det(G) / product of the paired gains
        NI = np.linalg.det(Gp) / np.prod(np.diag(Gp))
        return NI


