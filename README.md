# WOLFRAM 
## A small controls library for automatically paring MIMO systems 
![PyPI version](https://img.shields.io/pypi/v/wolfram)
![Python versions](https://img.shields.io/pypi/pyversions/wolfram)
![License](https://img.shields.io/pypi/l/wolfram)

[![Downloads](https://static.pepy.tech/badge/HSPiT)](https://pepy.tech/project/PACKAGE-NAME)
[![PyPI Downloads](https://img.shields.io/pypi/dm/hspit)](https://pypi.org/project/wolfram/)

[![Docs](https://img.shields.io/badge/docs-online-blue)](https://kongsbach.com)




# Installation

```bash
pip install wolfram
```
See the [example notebook](https://github.com/<user>/<repo>/blob/main/example.ipynb) for a full walkthrough.

# Automatic Pairing of MIMO systems
> [!NOTE]
> `G` must be a square, non-singular gain matrix.

```python
from wolfram import MIMO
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
