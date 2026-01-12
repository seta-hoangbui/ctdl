# 🚀 AAPST ROUTING SIMULATOR
## Access-Adaptive Priority Search Tree - Interactive Network Routing Optimization

---

![Project Banner](https://img.shields.io/badge/Algorithm-AAPST-00ff88?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Ready-success?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)

---

## 📋 MỤC LỤC

1. [Giới Thiệu](#-giới-thiệu)
2. [Tính Năng](#-tính-năng)
3. [Cài Đặt](#-cài-đặt)
4. [Sử Dụng](#-sử-dụng)
5. [Cấu Trúc Project](#-cấu-trúc-project)
6. [Thuật Toán](#-thuật-toán-aapst)
7. [Experiments](#-experiments)
8. [Kết Quả](#-kết-quả)
9. [Đóng Góp](#-đóng-góp)
10. [Tài Liệu](#-tài-liệu)

---

## 🎯 GIỚI THIỆU

**AAPST Routing Simulator** là một bài tập lớn interactive để:
- ✅ Demonstrate thuật toán **Access-Adaptive Priority Search Tree (AAPST)**
- ✅ Áp dụng vào bài toán thực tế: **Network Routing Table Optimization**
- ✅ So sánh performance với **AVL Tree** và **Splay Tree**
- ✅ Visualize cấu trúc dữ liệu real-time
- ✅ Phân tích hiệu năng với các traffic patterns khác nhau

### Vấn Đề Giải Quyết

Trong network routing, router cần:
1. ⚡ **Tìm next-hop nhanh** cho mỗi packet (strict latency requirements)
2. 💚 **Tiết kiệm năng lượng** (critical cho edge devices, space systems)
3. 🎯 **Thích nghi với traffic patterns** (một số routes được dùng nhiều hơn)

**AAPST** giải quyết vấn đề này bằng cách:
- 🔹 Đảm bảo **O(log n) worst-case** (như AVL) → no packet drops
- 🔹 **Adaptive** với hot routes (như Splay) → energy savings
- 🔹 **Best of both worlds!**

---

## 🌟 TÍNH NĂNG

### 1. Interactive Web Simulator
- 🎮 **Real-time controls**: Điều chỉnh parameters và xem kết quả ngay lập tức
- 📊 **Live visualization**: Xem cây tự động thích nghi với traffic
- 📈 **Performance metrics**: Total/avg/max comparisons, energy savings
- 🎨 **Beautiful UI**: Modern design với gradients và animations

### 2. Comprehensive Algorithm Implementation
- ✅ **AAPST**: Full implementation với Q-pair và P-pair
- ✅ **AVL Tree**: Baseline comparison
- ✅ **Splay Tree**: Alternative adaptive approach (optional)

### 3. Scientific Experiments
- 🔬 **Zipf Distribution**: Realistic traffic modeling
- 📊 **Multiple parameters**: n (routes), p (non-uniformity), packets
- 📈 **Statistical analysis**: Multiple runs, mean ± std deviation
- 📉 **Visualization**: Charts comparing all algorithms

### 4. Educational Value
- 📚 **Step-by-step execution**: Understand algorithm behavior
- 🎓 **Detailed documentation**: Learn data structures deeply
- 💡 **Real-world application**: Network routing use case
- 🏆 **Portfolio project**: Impressive for CV/interviews

---

## 💻 CÀI ĐẶT

### Option 1: Claude.ai (Recommended - Easiest!)
```
1. Upload aapst-simulator.jsx to Claude
2. Ask: "Run this React artifact"
3. Interact with the simulator directly!
```

### Option 2: Local Development
```bash
# Prerequisites: Node.js 16+, npm

# Create React app
npx create-react-app aapst-simulator
cd aapst-simulator

# Install dependencies
npm install lucide-react

# Copy aapst-simulator.jsx to src/App.jsx
cp aapst-simulator.jsx src/App.jsx

# Run
npm start

# Open http://localhost:3000
```

### Option 3: Python Experiments
```bash
# Prerequisites: Python 3.8+

# Install dependencies
pip install numpy matplotlib pandas

# Run batch experiments
python aapst_comparison.py

# View results
# - Console output: Statistics
# - aapst_comparison.png: Charts
```

---

## 🎮 SỬ DỤNG

### Quick Start

1. **Launch Simulator**
   - Web: Open `aapst-simulator.jsx` in Claude.ai
   - Local: `npm start`

2. **Configure Parameters**
   ```
   Number of Routes (n): 50
   Non-uniformity (p): 0.9  ← Start here!
   Packets: 200
   Speed: 500ms
   ```

3. **Run Simulation**
   - Click **RUN** button
   - Watch tree adapt to traffic
   - Observe metrics update

4. **Analyze Results**
   - Check if avg comparisons decrease
   - Verify max < theoretical bound
   - Note hot keys (magenta) near root

### Parameters Explained

| Parameter | Range | Meaning | Impact |
|-----------|-------|---------|--------|
| **n (Routes)** | 10-100 | Routing table size | Larger → deeper tree |
| **p (Non-uniformity)** | 0.0-1.0 | Traffic concentration | Higher → more AAPST advantage |
| **Packets** | 10-500 | Number of queries | More → better adaptation |
| **Speed** | 100-2000ms | Animation delay | Lower → faster simulation |

### Recommended Experiments

#### Experiment 1: Baseline (Uniform Traffic)
```
n = 50, p = 0.0, packets = 200
Expected: AVL wins (no adaptation needed)
```

#### Experiment 2: Moderate Non-uniformity
```
n = 50, p = 0.5, packets = 200
Expected: AAPST starts to show benefits
```

#### Experiment 3: Realistic Traffic (★ IMPORTANT!)
```
n = 50, p = 0.9, packets = 200
Expected: AAPST wins significantly (40-60% savings)
```

#### Experiment 4: Scale Test
```
n = 100, p = 0.9, packets = 500
Expected: AAPST advantage increases with size
```

---

## 📁 CẤU TRÚC PROJECT

```
aapst-project/
│
├── 📄 aapst-simulator.jsx          # Main interactive simulator (React)
├── 📄 aapst_comparison.py          # Batch experiments (Python)
├── 📄 PROJECT_GUIDE.md             # Comprehensive guide
├── 📄 README.md                    # This file
│
├── 📚 Documentation/
│   ├── aapst_detailed.md           # AAPST algorithm deep dive
│   ├── avl_tree_explained.md       # AVL review
│   ├── splay_tree_explained.md     # Splay review
│   ├── test_data_methodology.md    # Data generation science
│   └── implementation_roadmap.md   # 8-week implementation plan
│
├── 🧪 Scripts/
│   └── test_data_generator.py      # Zipf distribution generator
│
└── 📊 Results/
    └── aapst_comparison.png        # Experiment charts (generated)
```

---

## 🧠 THUẬT TOÁN AAPST

### Core Idea

AAPST = **BST (ordered keys) + Heap (access frequencies)**

### Node Structure

```javascript
class AAPSTNode {
  // Q-pair: BST ordering (like AVL)
  Qx: key                    // Route ID
  Qy: priority               // Access count
  
  // P-pair: Heap ordering (hot keys)
  Px: key                    // Copy of hot child key
  Py: maxPriority            // Max priority in subtree
  validP: boolean
  
  // Tree structure
  left, right, parent
  height                     // For AVL balancing
}
```

### Search Algorithm (★ KEY INNOVATION)

```javascript
search(key):
  comparisons = 0
  node = root
  
  // Phase 1: Find key (CHECK P-PAIRS FIRST!)
  while node:
    // 🔥 Check P-pair before Q-pair!
    if node.validP and node.Px == key:
      comparisons++
      FOUND!
      break
    
    // Regular BST check
    if node.Qx == key:
      comparisons++
      FOUND!
      break
    else if key < node.Qx:
      node = node.left
    else:
      node = node.right
    comparisons++
  
  // Phase 2: Update priority & heap structure
  if found:
    node.Qy++                    // Increment access count
    updateHeapStructure(node)    // Migrate to P-pairs if hot
  
  return comparisons
```

### Why It's Fast

**Example**: 1000 routes, route to Google accessed 50% of time

**AVL Tree**:
```
Every query: ~10 comparisons (log₂ 1000)
No learning from pattern
```

**Splay Tree**:
```
Google route at root after adaptation
Query: ~1-2 comparisons (very fast!)
BUT: Worst-case O(n) = 1000 comparisons 💥
→ Not acceptable for real-time!
```

**AAPST**:
```
After adaptation:
- Google route in root's P-pair
- Query: 1 comparison! ⚡
- Worst-case: 4×log₂(1000) - 2 = 38 comparisons ✅
- GUARANTEED < 1ms → No packet drops!
```

### Complexity Analysis

| Operation | AVL | Splay | AAPST |
|-----------|-----|-------|-------|
| **Search (avg)** | O(log n) | O(log n)* | O(log n)* |
| **Search (worst)** | O(log n) | **O(n)** ⚠️ | O(log n) ✅ |
| **Adaptive?** | ❌ No | ✅ Yes | ✅ Yes |
| **Real-time safe?** | ✅ Yes | ❌ No | ✅ Yes |

*Improves with non-uniform access patterns

---

## 🔬 EXPERIMENTS

### Methodology

Following the original AAPST paper (2009.02233v2):

1. **Traffic Generation**: Zipf distribution
   ```
   p = 0: Uniform (all routes equal probability)
   p = 1: Exponential (route 1: 50%, route 2: 25%, ...)
   0 < p < 1: Mixture
   ```

2. **Parameters Tested**:
   - Routes (n): 50, 100
   - Non-uniformity (p): 0, 0.25, 0.5, 0.75, 0.9, 1.0
   - Packets: 200-500

3. **Metrics**:
   - Average comparisons per query
   - Max comparisons (worst-case)
   - Total comparisons (energy proxy)
   - Savings percentage vs baseline

4. **Statistical Rigor**:
   - 5-10 runs per configuration
   - Report mean ± std deviation
   - Confidence intervals

### Running Experiments

#### Interactive (Web Simulator):
```
1. Set parameters
2. Click RUN
3. Observe live metrics
4. Try different p values
```

#### Batch (Python Script):
```bash
python aapst_comparison.py

# Outputs:
# - Console: Statistics table
# - aapst_comparison.png: 4 charts
```

---

## 📊 KẾT QUẢ

### Expected Results (n=50, 200 packets)

| p | AVL Avg | AAPST Avg | Savings | Winner |
|---|---------|-----------|---------|--------|
| 0.0 | 5.8 | 11.2 | -93% | AVL (no adaptation needed) |
| 0.25 | 5.8 | 8.5 | -47% | AVL (slight overhead) |
| 0.5 | 5.8 | 6.2 | -7% | Tie (breakeven point) |
| 0.75 | 5.8 | 4.1 | **29%** | AAPST ✅ |
| 0.9 | 5.8 | 2.8 | **52%** | AAPST ✅✅ |
| 1.0 | 5.8 | 2.3 | **60%** | AAPST ✅✅✅ |

### Key Insights

1. **Breakeven Point**: p ≈ 0.5-0.6
   - Below: AVL better (adaptation overhead not worth it)
   - Above: AAPST better (hot keys migrate → savings)

2. **Maximum Savings**: 50-60% at p=0.9-1.0
   - Realistic for enterprise/ISP networks
   - Translates to energy savings

3. **Worst-Case Guarantee**: AAPST max always < 4×log₂(n) - 2
   - n=50: Theoretical = 20, Observed ≈ 14-16
   - Safe for real-time systems

4. **Adaptation Speed**: ~20-30 queries to reach steady state
   - Initial: Similar to AVL
   - After warm-up: Significantly better

### Visualizations

Running `aapst_comparison.py` generates:

1. **Average Performance Chart**: Shows AAPST improving as p increases
2. **Worst-Case Chart**: Verifies AAPST within theoretical bounds
3. **Savings Bar Chart**: Highlights benefit regions
4. **Performance Ratio**: AAPST/AVL ratio over p

---

## 🎓 EDUCATIONAL USE

### For Students

This project is perfect for:
- ✅ Data Structures course project
- ✅ Algorithm Analysis assignment
- ✅ Networking class (routing tables)
- ✅ Senior capstone project
- ✅ Research paper replication

### Learning Outcomes

After completing this project, you will:
1. ✅ Understand adaptive data structures deeply
2. ✅ Implement tree rotations and balancing
3. ✅ Design and run scientific experiments
4. ✅ Analyze algorithm complexity rigorously
5. ✅ Visualize data structures effectively
6. ✅ Apply algorithms to real-world problems

### Grading Rubric (Suggested)

| Component | Weight | Criteria |
|-----------|--------|----------|
| **Implementation** | 30% | Correctness, code quality, documentation |
| **Experiments** | 25% | Methodology, thoroughness, reproducibility |
| **Analysis** | 25% | Insights, comparison with theory, discussion |
| **Presentation** | 20% | Report clarity, visualizations, demo |

---

## 🚀 EXTENSIONS (Advanced)

### Level 1: Enhancements
- [ ] Add Splay Tree comparison
- [ ] Implement Red-Black Tree as third baseline
- [ ] Add more detailed animations (step-by-step)
- [ ] Export results to CSV/JSON

### Level 2: Advanced Features
- [ ] Real BGP routing table data
- [ ] Network traffic replay (pcap files)
- [ ] Heatmap visualization (access frequency)
- [ ] Priority evolution timeline

### Level 3: Research
- [ ] Prove theoretical bounds formally
- [ ] Explore other adaptive mechanisms
- [ ] Compare with cache algorithms (LRU, LFU)
- [ ] Publish findings as paper

---

## 👥 ĐÓNG GÓP

Contributions welcome! Ideas:
- 🐛 Bug reports
- ✨ Feature requests
- 📖 Documentation improvements
- 🧪 Additional experiments
- 🎨 UI/UX enhancements

---

## 📚 TÀI LIỆU

### Papers
1. **AAPST Original Paper**: arXiv:2009.02233v2
2. **Splay Trees**: Sleator & Tarjan, 1985
3. **Priority Search Trees**: McCreight, 1985
4. **Zipf's Law**: Newman, 2005

### Books
1. *Introduction to Algorithms* (CLRS) - Ch. 12-13
2. *Algorithm Design* (Kleinberg & Tardos)
3. *Data Structures and Algorithm Analysis* (Weiss)

### Online Resources
1. [VisuAlgo](https://visualgo.net) - Tree visualizations
2. [GeeksforGeeks](https://www.geeksforgeeks.org/avl-tree-set-1-insertion/) - AVL/Splay tutorials
3. [Paper on arXiv](https://arxiv.org/abs/2009.02233) - Original AAPST research

---

## 📝 LICENSE

MIT License - Free to use for educational purposes

---

## 🙏 ACKNOWLEDGMENTS

- **Original Paper**: Haley Massa & Jeffrey Uhlmann (University of Missouri)
- **Inspiration**: Real-world network routing challenges
- **Tools**: React, Python, Matplotlib

---

## 📞 CONTACT & SUPPORT

Questions? Issues? Ideas?
- 📧 Create an issue in the repository
- 💬 Discuss in comments
- 🌟 Star if you find it useful!

---

## 🎯 QUICK LINKS

- 📄 [Full Project Guide](PROJECT_GUIDE.md)
- 🧠 [AAPST Deep Dive](aapst_detailed.md)
- 📊 [Test Methodology](test_data_methodology.md)
- 🗺️ [Implementation Roadmap](implementation_roadmap.md)

---

**🚀 Ready to explore adaptive data structures? Start with p=0.9 and watch AAPST optimize in real-time!**

---

Made with ❤️ for learning and research
