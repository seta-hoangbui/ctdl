# BÀI TẬP LỚN: AAPST ROUTING SIMULATOR
## Hệ Thống Mô Phỏng Bảng Định Tuyến Thích Nghi

---

## 📋 TỔNG QUAN DỰ ÁN

### Mục tiêu
Xây dựng hệ thống **interactive simulator** để:
1. ✅ Demonstrate thuật toán AAPST hoạt động như thế nào
2. ✅ So sánh performance với AVL Tree và Splay Tree
3. ✅ Áp dụng vào bài toán thực tế: **Network Routing Table**
4. ✅ Visualize cấu trúc dữ liệu real-time
5. ✅ Phân tích hiệu năng với các tham số khác nhau

### Đặc điểm nổi bật
- 🎯 **Core Algorithm**: Full AAPST implementation với Q-pair và P-pair
- 📊 **Real-time Visualization**: Xem cây tự động thích nghi với traffic
- 🎮 **Interactive Controls**: Điều chỉnh tham số và quan sát kết quả
- 📈 **Performance Analytics**: Metrics chi tiết về comparisons, energy savings
- 🌈 **Beautiful UI**: Gradient, animations, modern design

---

## 🎯 CÁC THAM SỐ NHẬP VÀO

### 1. **Number of Routes (n)**: 10-100
**Ý nghĩa**: Kích thước bảng định tuyến (số routes trong router)

**Giá trị đề xuất**:
- `n = 20`: Small network (home router)
- `n = 50`: Medium network (enterprise)
- `n = 100`: Large network (ISP edge router)

**Impact**: 
- n càng lớn → tree càng sâu → worst-case comparisons tăng
- AAPST advantage tăng khi n lớn với non-uniform traffic

---

### 2. **Non-uniformity Parameter (p)**: 0.0 - 1.0
**Ý nghĩa**: Mức độ tập trung của traffic (Zipf distribution)

**Giá trị**:
- `p = 0.0`: Uniform distribution (mọi route đều được access đồng đều)
- `p = 0.5`: Mixed (50% uniform, 50% exponential)
- `p = 0.9`: Highly skewed (90% traffic → 10% routes) - **REALISTIC!**
- `p = 1.0`: Pure exponential (Zipf's Law)

**Ví dụ p = 0.9**:
```
Route 1 (Google DNS):     30% packets
Route 2 (Cloudflare CDN): 20% packets  
Route 3 (AWS):            15% packets
Route 4-10:               25% packets
Route 11-50:              10% packets
```

**Impact**:
- p = 0 → AVL wins (no adaptation needed)
- p > 0.7 → AAPST wins significantly (hot keys migrate up)
- p càng cao → energy savings càng lớn

---

### 3. **Number of Packets**: 10-500
**Ý nghĩa**: Số lượng packets cần route (queries to process)

**Giá trị đề xuất**:
- `100`: Quick demo
- `200-300`: Thấy rõ adaptation
- `500`: Full statistics

**Impact**:
- Số packets nhiều → tree có đủ thời gian adapt
- Thấy rõ sự khác biệt giữa initial state và steady state

---

### 4. **Animation Speed**: 100-2000ms
**Ý nghĩa**: Delay giữa các query (cho visualization)

**Giá trị**:
- `100ms`: Fast (để chạy nhanh experiments)
- `500ms`: Medium (quan sát được từng bước)
- `1000-2000ms`: Slow (học thuật toán chi tiết)

---

## 🔥 CORE ALGORITHM HIGHLIGHTS

### AAPST Search Algorithm (Điểm mấu chốt!)

```javascript
search(key) {
  // Phase 1: Find key (CHECK P-PAIRS FIRST!)
  while (node) {
    // 🔥 INNOVATION: Check P-pair trước!
    if (node.validP && node.Px === key) {
      // Hot key found immediately!
      comparisons = 1;
      break;
    }
    
    // Then regular BST search
    if (node.Qx === key) {
      found = true;
      break;
    }
    // Navigate left/right...
  }
  
  // Phase 2: INCREMENT PRIORITY và update heap
  if (found) {
    node.Qy++;  // Access count++
    updateHeapStructure(node);  // Migrate up if hot
  }
}
```

### Tại sao P-pair quan trọng?

**Ví dụ cụ thể**:
```
Initial state:
        50
       /  \
     25    75
    /  \
   10   35

After 100 queries cho route 10:
        50 [P: 10, Py=100]  ← 10 ở P-pair!
       /  \
     25    75
    /  \
   10*   35
   
Query route 10:
- Step 1: Check root's P-pair → FOUND! (1 comparison)
- Traditional BST: Root → Left → Left = 3 comparisons
→ 66% savings! ⚡
```

---

## 📊 METRICS EXPLAINED

### 1. **Total Comparisons**
- Tổng số key comparisons qua tất cả queries
- **Càng thấp = càng efficient**
- AAPST target: Giảm 40-60% so với AVL ở p=0.9

### 2. **Average Comparisons** 
- Trung bình comparisons per query
- Formula: `Total Comparisons / Total Queries`
- **Theoretical bounds**:
  - AVL: ~log₂(n) (constant)
  - AAPST: Giảm dần khi tree adapts
  
### 3. **Max Comparisons**
- Worst-case trong toàn bộ sequence
- **Critical cho real-time systems!**
- **Bounds**:
  - AVL: log₂(n)
  - Splay: O(n) - DANGEROUS! ⚠️
  - AAPST: 4×log₂(n) - 2 - SAFE! ✅

### 4. **Queries Processed**
- Số packets đã route
- Track progress của simulation

---

## 🎨 VISUALIZATION GUIDE

### Node Colors Meaning:

1. **🔵 Cyan (#00d4ff)**: Regular node
   - Normal BST node, chưa được access nhiều
   
2. **🟢 Green (#00ff88)**: Has P-pair
   - Node này chứa hot key ở P-pair
   - Con của nó có key được access nhiều
   
3. **🟣 Magenta (#ff00ff)**: Hot key (5+ accesses)
   - Key này được access ≥ 5 lần
   - Đang migrate lên gần root
   
4. **🟠 Orange (#ffaa00)**: Current search path
   - Đường đi của query hiện tại
   - Highlight để theo dõi algorithm

### Priority Badges:
- Số nhỏ bên cạnh node = access count (Qy)
- Càng lớn → càng "hot"
- P-pair text dưới node = key được promote

---

## 📈 EXPECTED RESULTS

### Experiment 1: p = 0 (Uniform)
```
Expected:
- AVL: ~log₂(n) comparisons (baseline)
- AAPST: ~2×log₂(n) comparisons (overhead)

Conclusion:
→ AVL wins khi traffic uniform
→ AAPST overhead không đáng kể (~2x)
```

### Experiment 2: p = 0.5 (Mixed)
```
Expected:
- AVL: ~log₂(n) comparisons (không đổi)
- AAPST: ~1.5×log₂(n) → log₂(n) (giảm dần)

Conclusion:
→ AAPST bắt đầu có lợi thế
→ Hot keys migrate lên → savings
```

### Experiment 3: p = 0.9 (Realistic)
```
Expected:
- AVL: ~log₂(n) comparisons (không đổi)
- AAPST: 
  - Initial: ~2×log₂(n)
  - Steady-state: ~0.4×log₂(n)  ← 60% reduction! 🔥

Conclusion:
→ AAPST wins significantly!
→ Top 10 routes: 1-2 comparisons
→ Energy savings: ~50-60%
```

---

## 🚀 CÁCH SỬ DỤNG

### Bước 1: Setup tham số
```
1. Chọn n = 50 routes
2. Đặt p = 0.9 (realistic traffic)
3. Packets = 200
4. Speed = 500ms (để quan sát)
```

### Bước 2: Chạy simulation
```
1. Click "RUN" button
2. Quan sát:
   - Node colors thay đổi (hot keys → magenta)
   - P-pairs xuất hiện (green nodes)
   - Search paths (orange highlight)
   - Stats update real-time
```

### Bước 3: Phân tích kết quả
```
Nhìn vào:
- Avg Comparisons: Có giảm không?
- Max Comparisons: < 4×log₂(n)?
- Hot keys (magenta): Có ở gần root?
- P-pairs: Top routes có trong P-pairs?
```

### Bước 4: Thử nghiệm khác
```
Experiment với:
- p = 0 → So sánh với AVL
- p = 1.0 → Extreme case
- n = 100 → Larger network
- Nhiều runs → Statistical significance
```

---

## 💡 CÂU HỎI NGHIÊN CỨU

### Để làm report tốt, trả lời các câu hỏi:

1. **Tại sao AAPST có overhead khi p=0?**
   - Check P-pairs thêm 1 comparison/node
   - Update heap structure
   - Không có benefit vì traffic uniform

2. **Tại breakpoint nào AAPST > AVL?**
   - Experiment: p = 0.1, 0.2, ..., 0.9
   - Tìm giá trị p mà avg comparisons bằng nhau
   - Report: "AAPST beneficial khi p > 0.6"

3. **Hot keys migrate nhanh như thế nào?**
   - Measure: Số queries cần để key lên P-pair
   - Plot: Priority evolution over time
   - Answer: "After ~20 accesses, key ở root's P-pair"

4. **Energy savings thực tế?**
   - Assumption: 1 comparison = X nanojoules
   - Calculate: Total energy với AVL vs AAPST
   - Report: "60% energy savings ở p=0.9"

5. **Worst-case thực tế vs theoretical?**
   - Theoretical: 4×log₂(n) - 2
   - Observed: Max comparisons trong 500 queries
   - Gap: "Thực tế ~30% thấp hơn worst-case"

---

## 📝 TASKS CHO BÀI TẬP LỚN

### ✅ Level 1: Cơ bản (Pass)
- [ ] Chạy được simulator
- [ ] Hiểu được tham số n, p, packets
- [ ] Explain AAPST algorithm (Q-pair, P-pair)
- [ ] So sánh với AVL qualitatively
- [ ] Report kết quả cho p=0, 0.5, 0.9

### ✅ Level 2: Nâng cao (Good)
- [ ] Implement thêm Splay Tree comparison
- [ ] Thêm charts (line chart: comparisons over time)
- [ ] Statistical analysis (mean ± std, 10 runs)
- [ ] Tìm breakpoint p* (AAPST = AVL)
- [ ] Analyze energy savings

### ✅ Level 3: Xuất sắc (Excellent)
- [ ] Real routing data (BGP dumps)
- [ ] Extended visualization (heatmap, animation smoothing)
- [ ] Performance optimization (C++ implementation)
- [ ] Theoretical analysis (prove bounds)
- [ ] Publication-quality report với LaTeX

---

## 🎓 DELIVERABLES

### 1. Code
```
✅ aapst-simulator.jsx (provided)
✅ Additional implementations:
   - avl-tree.js
   - splay-tree.js (optional)
   - data-generator.js
```

### 2. Report (15-20 pages)
```
Structure:
1. Introduction (bài toán, motivation)
2. Background (AVL, Splay, AAPST theory)
3. Algorithm Implementation
4. Experimental Methodology
   - Parameters
   - Data generation (Zipf)
   - Metrics
5. Results & Analysis
   - Comparison với AVL
   - p sensitivity analysis
   - Energy savings
6. Discussion
   - Strengths/weaknesses
   - Real-world applicability
7. Conclusion
References
```

### 3. Presentation (10-15 slides)
```
1. Problem Statement
2. Why AAPST? (Comparison table)
3. Algorithm Overview (Q-pair, P-pair)
4. Demo video (simulator running)
5. Key Results (charts)
6. Conclusion
```

---

## 🔬 MỞ RỘNG (BONUS)

### 1. Thêm Splay Tree
```javascript
class SplayTree {
  search(key) {
    // Find + splay to root
  }
}

// So sánh 3 trees:
- AVL: Baseline (stable)
- Splay: Best adaptive (no worst-case)
- AAPST: Balanced approach
```

### 2. Real Data
```python
# Parse BGP routing table
import bgpdump
routes = parse_bgp_dump('routeviews.pfx2as')

# Replay real traffic
packets = load_netflow_data('isp-traffic.csv')
```

### 3. Advanced Metrics
```
- Cache hit rate
- Heat map (which nodes accessed most)
- Comparison distribution histogram
- Priority evolution timeline
```

### 4. Interactive Features
```
- Manual query input
- Step-by-step debugging
- Tree state export/import
- Performance profiling
```

---

## ⚡ QUICK START

### Run trong Claude.ai:
1. Code đã được tạo sẵn: `aapst-simulator.jsx`
2. Artifact sẽ render tự động
3. Interact với UI để test

### Run locally:
```bash
# Setup React project
npx create-react-app aapst-project
cd aapst-project

# Copy code vào src/App.jsx
# Install dependencies
npm install lucide-react

# Run
npm start
```

---

## 📚 TÀI LIỆU THAM KHẢO

1. **Paper gốc**: 2009.02233v2.pdf (AAPST)
2. **Splay Tree**: Sleator & Tarjan, 1985
3. **Priority Search Tree**: McCreight, 1985
4. **Zipf's Law**: Newman, 2005
5. **Network Traffic Analysis**: Breslau et al., 1999

---

## 🎯 EVALUATION RUBRIC

### Hiểu thuật toán (30%):
- Giải thích Q-pair, P-pair
- Tại sao check P-pair trước?
- Heap update mechanism
- Worst-case analysis

### Implementation (30%):
- Code chạy đúng
- Edge cases handled
- Clean code structure
- Documentation

### Experiments (25%):
- Methodology rõ ràng
- Đủ test cases (p=0, 0.5, 0.9)
- Statistical rigor
- Visualization quality

### Analysis (15%):
- Insight về results
- Compare với theory
- Discuss limitations
- Future work

---

## 🌟 TIPS THÀNH CÔNG

1. **Bắt đầu với p=0.9**: Thấy rõ nhất AAPST advantage
2. **Run nhiều lần**: Statistics cần multiple runs
3. **Visualize everything**: Charts help understanding
4. **Compare với theory**: Verify implementation correctness
5. **Document assumptions**: Rõ ràng về test setup

---

## ❓ FAQ

**Q: Tại sao cây không cân bằng hoàn hảo?**
A: AAPST dùng AVL balancing, nên luôn cân bằng. Nếu thấy lệch, check implementation.

**Q: P-pairs xuất hiện chậm?**
A: Normal! Cần nhiều accesses để priority đủ cao.

**Q: Tại sao initial comparisons cao?**
A: Tree chưa adapt. Sau warm-up sẽ giảm.

**Q: Max comparisons > theoretical bound?**
A: Bug! Check implementation updateHeapStructure.

---

## 🎉 KẾT LUẬN

Bài tập lớn này giúp bạn:
✅ Hiểu sâu AAPST algorithm
✅ Hands-on với adaptive data structures
✅ Apply vào real problem (routing)
✅ Practice experimentation & analysis
✅ Build impressive portfolio project

**Success metric**: 
Sau khi hoàn thành, bạn có thể tự tin explain AAPST cho bất kỳ ai, và demonstrate nó hoạt động tốt hơn AVL/Splay trong realistic scenarios!

Good luck! 🚀
