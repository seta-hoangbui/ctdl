# Roadmap Thực Hiện Đồ Án AAPST - Routing Table

## TÓM TẮT 3 PHẦN ĐÃ HỌC

### 1️⃣ BÀI TOÁN ROUTING TABLE

**Input**: 
- Routing table với n routes (destination → next-hop)
- Stream of packets cần forward

**Output**:
- Next-hop cho mỗi packet
- Performance metrics: avg/worst-case lookup time

**Lợi ích**:
- ✅ Đảm bảo SLA (no packet loss)
- ✅ Giảm latency trung bình cho hot routes
- ✅ Tiết kiệm năng lượng (critical cho edge devices)

---

### 2️⃣ TẠI SAO AAPST VƯỢT TRỘI

| Feature | AVL | Splay | AAPST |
|---------|-----|-------|-------|
| **Worst-case** | O(log n) ✅ | O(n) ❌ | O(log n) ✅ |
| **Adaptive** | No ❌ | Yes ✅ | Yes ✅ |
| **Real-time safe** | Yes ✅ | No ❌ | Yes ✅ |
| **Energy efficient** | No ❌ | Yes ✅ | Yes ✅ |

**Điểm mấu chốt**:
- **BST skeleton** (Qx ordering) → O(log n) guarantee
- **Heap overlay** (Py priorities) → Hot keys migrate up
- **Best of both worlds**! 🎯

---

### 3️⃣ DỮ LIỆU THỬ NGHIỆM

**Parameter p**:
- p=0: Uniform (baseline - AVL wins)
- p=1: Exponential (Zipf's Law - AAPST wins)
- 0<p<1: Mixed (realistic)

**Cơ sở khoa học**:
- Zipf Distribution (proven in network traffic)
- Working Set Theory
- Validated với real ISP data

**Test scale**:
- n: 100 → 100,000 routes
- Queries: 5 million per experiment
- Metrics: avg, max, distribution of comparisons

---

## ROADMAP THỰC HIỆN (8-12 tuần)

### 🔵 PHASE 1: Foundation (Week 1-2)

#### Week 1: Implement cấu trúc cơ bản
```
□ AVL Tree
  - Node structure
  - Insert, delete, search
  - Rotation operations
  - Validation tests

□ Splay Tree  
  - Node structure
  - Splay operations (zig, zig-zig, zig-zag)
  - Insert, delete, search
  - Validation tests
```

#### Week 2: Test Data Generator
```
□ Implement TestDataGenerator class
  - Uniform sampling
  - Exponential sampling (Zipf)
  - Mixed sampling with parameter p
  
□ Validation
  - Verify distribution correctness
  - Plot và analyze
  - Compare với theoretical distribution
```

**Deliverable**: Working AVL, Splay, và data generator

---

### 🟢 PHASE 2: AAPST Implementation (Week 3-5)

#### Week 3: Basic AAPST
```
□ Node structure với Q-pair và P-pair
□ BST operations (giống AVL)
□ Basic search (chưa có adaptive)
□ Insert và delete
```

#### Week 4: Adaptive Mechanism
```
□ Priority increment on access
□ Heap property maintenance
□ P-pair update algorithm:
  - Delete P-pair
  - Reinsert P-pair
□ Balance maintenance
```

#### Week 5: Testing và Debugging
```
□ Unit tests cho từng operation
□ Invariant validation:
  - BST property check
  - Heap property check
  - Balance check
□ Edge case testing
```

**Deliverable**: Fully functional AAPST

---

### 🟡 PHASE 3: Experiments (Week 6-8)

#### Week 6: Basic Comparisons
```
□ Implement comparison framework
□ Metric collection:
  - Comparisons per query
  - Max comparisons per sequence
  - Average comparisons
□ Test với p=0, 0.5, 1.0
□ Reproduce paper's Figure 9, 11, 13
```

#### Week 7: Routing Table Simulation
```
□ Model realistic routing scenarios:
  - Enterprise router (10K routes)
  - ISP edge router (100K routes)
  - p=0.9 (90% exponential)
  
□ Metrics specific to routing:
  - Packet forwarding time
  - Worst-case latency
  - Energy consumption estimate
  
□ Reproduce paper's Figure 14, 15
```

#### Week 8: Comprehensive Analysis
```
□ Vary parameters:
  - n: 100, 1K, 10K, 100K
  - p: 0, 0.25, 0.5, 0.75, 0.9, 1.0
  - Query count: 1M, 5M
  
□ Statistical analysis:
  - Mean ± std deviation
  - Confidence intervals
  - Performance breakeven points
```

**Deliverable**: Complete experimental results

---

### 🔴 PHASE 4: Visualization & Report (Week 9-10)

#### Week 9: Visualizations
```
□ Performance charts:
  - Avg comparisons vs p (các giá trị n)
  - Worst-case comparisons distribution
  - Comparison với AVL, Splay
  
□ Routing-specific plots:
  - Latency distribution
  - Energy savings estimation
  - Traffic concentration (Zipf validation)
  
□ Interactive demo (optional):
  - Web interface để visualize tree structure
  - Real-time query animation
```

#### Week 10: Documentation
```
□ Report structure:
  1. Giới thiệu bài toán
  2. Lý thuyết (AVL, Splay, AAPST)
  3. Thuật toán implementation
  4. Experimental methodology
  5. Results & analysis
  6. Conclusion
  
□ Code documentation:
  - Docstrings
  - README
  - Usage examples
```

**Deliverable**: Final report + code

---

### 🟣 PHASE 5: Extensions (Optional, Week 11-12)

```
□ Real routing table data:
  - Parse BGP dumps
  - Real traffic traces
  
□ Optimizations:
  - Reduce redundant comparisons (paper's footnote)
  - Cache-aware implementation
  - Parallel queries
  
□ Additional comparisons:
  - Red-Black Tree
  - Treap
  - Skip List
  
□ Practical deployment:
  - Kernel module (Linux routing table)
  - DPDK integration
  - Performance on real hardware
```

---

## TECH STACK ĐỀ XUẤT

### Programming:
- **Python**: Prototyping, experiments, visualization
- **C/C++**: High-performance implementation (optional)

### Libraries:
```python
# Core
import numpy as np
import random
from typing import List, Tuple, Optional
from dataclasses import dataclass

# Visualization  
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Testing
import pytest
import unittest

# Performance
import time
import cProfile
```

### Tools:
- **Git**: Version control
- **Jupyter Notebook**: Interactive experiments
- **LaTeX**: Report writing (Overleaf)

---

## CHECKLIST HOÀN THÀNH

### Code:
- [ ] AVL Tree implementation
- [ ] Splay Tree implementation  
- [ ] AAPST implementation
- [ ] Test data generator
- [ ] Comparison framework
- [ ] All tests passing

### Experiments:
- [ ] Basic comparison (p=0, 0.5, 1.0)
- [ ] Full sweep (all n, p combinations)
- [ ] Routing table simulation
- [ ] Statistical validation

### Documentation:
- [ ] Code comments và docstrings
- [ ] README với usage examples
- [ ] Final report (15-20 pages)
- [ ] Presentation slides

### Validation:
- [ ] Results match paper's trends
- [ ] AAPST worst-case = O(log n)
- [ ] AAPST adaptive performance close to Splay
- [ ] Statistical significance confirmed

---

## TIPS THÀNH CÔNG

1. **Start simple**: Implement AVL first, nó là foundation
2. **Test incrementally**: Đừng đợi đến cuối mới test
3. **Visualize early**: Plot giúp bạn catch bugs sớm
4. **Follow paper closely**: Especially cho data generation
5. **Document as you go**: Easier than doing it at the end
6. **Ask for help**: Stack Overflow, paper authors, advisors

---

## KẾT QUẢ MONG ĐỢI

Sau khi hoàn thành, bạn sẽ có:

✅ **Hiểu sâu** về adaptive data structures
✅ **Implementation** của 3 search trees (AVL, Splay, AAPST)
✅ **Experimental framework** để compare algorithms
✅ **Real-world application** (routing table)
✅ **Publication-quality results** (reproduce paper)
✅ **Strong foundation** cho research hoặc industry work

---

## TÀI LIỆU THAM KHẢO

### Papers:
1. AAPST paper (2009.02233v2.pdf) - BẮT BUỘC đọc kỹ
2. Splay Tree [Sleator & Tarjan, 1985]
3. Priority Search Tree [McCreight, 1985]
4. Zipf's Law in Internet Traffic [Breslau et al. 1999]

### Books:
1. "Introduction to Algorithms" (CLRS) - Chapter 12-13
2. "Algorithm Design" (Kleinberg & Tardos)
3. "Data Structures and Algorithm Analysis" (Weiss)

### Online:
1. VisuAlgo.net - Tree visualizations
2. GeeksforGeeks - Implementation references
3. Stack Overflow - Debugging help

Good luck! 🚀
