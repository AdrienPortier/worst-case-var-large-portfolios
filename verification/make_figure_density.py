"""Coordinates of the density in the left panel of the numerical figure."""
import numpy as np
from scipy.stats import gamma
g=lambda x:.1*2*np.exp(-2*x)+.6*gamma.pdf(x,100,scale=.03)+.15*gamma.pdf(x,100,scale=.08)+.15*.5*(x/3)**.5/(1+(x/3)**1.5)**2
xs=np.unique(np.concatenate([np.linspace(0,2,9),np.linspace(2,4,41),np.linspace(4,5.5,7),np.linspace(5.5,11,34),np.linspace(11,14,7)]))
print(' '.join(f'({x:.3g},{g(x):.4f})' for x in xs))
