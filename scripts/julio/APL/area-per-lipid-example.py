import MDAnalysis as mda
from MDAnalysis.tests.datafiles import PSF, DCD, GRO, XTC

import warnings 
# Supress some MDAnalysis warnings about PSF files
warnings.filterwarnings('ignore')

from matplotlib import pyplot as plt 

print(mda.Universe(PSF, DCD))
print("using MDAnalysis version", mda.__version__)



