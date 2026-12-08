# STARLAB 
## A small controls library for automatically pairing MIMO systems 
Automatic input/output pairing for MIMO control systems using the relative gain array (RGA) and normalized RGA (NRGA).
Based on the normalized RGA (NRGA) pairing method by Fatehi and Shariati [[1]](#references).

![PyPI version](https://img.shields.io/pypi/v/starlab)
![License](https://img.shields.io/pypi/l/starlab)

[![Downloads](https://static.pepy.tech/badge/starlab)](https://pepy.tech/project/starlab)
[![PyPI Downloads](https://img.shields.io/pypi/dm/starlab)](https://pypi.org/project/starlab/)

[![Docs](https://img.shields.io/badge/docs-online-blue)](https://kongsbach.com)




# Installation

```bash
pip install starlab
```
See the [example notebook](https://github.com/Emil-Kongsbach/starlab/blob/main/example.ipynb) for a full walkthrough.
### Dependencies
- Python >= 3.9
- [NumPy](https://numpy.org/)
- [SciPy](https://scipy.org/)
# Automatic Pairing of MIMO systems
> [!NOTE]
> `G` must be a square, non-singular gain matrix.

```python
from starlab import MIMO
import numpy as np

# 6x6, steady-state gains example
G6 = np.array([[ 7,  8,  9, 10,  7,  9],
               [ 8,  9,  7, 11,  6,  7],
               [ 9,  8, 12, 12, 11, 10],
               [11, 12,  8,  7,  9, 10],
               [ 6, 11,  8, 11,  8,  8],
               [10,  9,  8,  8,  9, 12]])

system=MIMO(G6)
# Expected: y1-u6, y2-u1, y3-u5, y4-u3, y5-u2, y6-u4
y, u = system.pair() 
```

## RGA and normalized RGA
```python
# Relative gain array 
RGA=system.RGA
print(RGA)

# Normalized RGA
NRGA=system.NRGA
print(NRGA)
```

# References

[1] A. Fatehi and A. Shariati, "Automatic Pairing of MIMO Plants Using Normalized RGA," in *Proc. 2007 Mediterranean Conference on Control & Automation (MED)*, Athens, Greece, July 27–29, 2007.
