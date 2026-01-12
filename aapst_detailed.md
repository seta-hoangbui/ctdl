# AAPST - Access-Adaptive Priority Search Tree

## Ý tưởng cốt lõi:
**Kết hợp BST (ordered keys) + Heap (access frequencies)**

## Cấu trúc Node (Khác biệt chính):
```python
class AAPSTNode:
    # Q-pair: BST ordering (như AVL)
    Qx: Comparable      # Key (e.g., IP prefix)
    Qy: int            # Access count (priority)
    
    # P-pair: Heap ordering (như Splay nhưng controlled)
    Px: Comparable      # Key copy (if this is max in subtree)
    Py: int            # Max priority in subtree
    valid_P: bool      # P-pair có hợp lệ không?
    
    left: AAPSTNode
    right: AAPSTNode
    parent: AAPSTNode
```

## Invariants (Điều kiện duy trì):

### 1. BST Property (theo Qx):
```
∀ node N:
  left subtree: all Qx < N.Qx
  right subtree: all Qx > N.Qx
```
→ Giống AVL, đảm bảo tìm kiếm O(log n)

### 2. Heap Property (theo Py):
```
∀ node N with valid P-pair:
  N.Py ≥ max(left.Py, right.Py)
  N.Px is the key with highest Qy in subtree
```
→ Hot keys "nổi" lên gần root

### 3. Balance Property:
```
Tree maintains balance like AVL
→ Height = O(log n)
```

## So sánh trực quan:

```
AVL Tree (1000 routes):
           500
          /   \
       250     750
       / \     / \
     ...............
     (cân bằng nhưng cứng nhắc)
     
Route đến Google: depth ~10
Route đến unknown.xyz: depth ~10
→ Không phân biệt!


Splay Tree (sau 1000 queries Google):
         google.com
              \
               500
                \
                750
                 ...
(Google ở root, nhanh!)
(Nhưng worst-case: cây lệch → O(n))


AAPST (Best of both worlds):
         500 [Qx=500, Qy=2]
         P: [Px=google, Py=500]  ← Hot key ở P-pair!
        /   \
      250    750
      ...   ...
      
BST skeleton: Cân bằng (AVL-like)
Heap overlay: Hot keys ở P-pairs gần root
→ Google check ở P-pair đầu tiên!
→ Worst-case: vẫn phải traverse O(log n)
```

## Thuật toán Search (Khác biệt quan trọng):

```python
def search_and_update(key):
    comparisons = 0
    node = root
    found_node = None
    
    # Phase 1: Find key (like BST but check P-pairs first!)
    while node:
        comparisons += 1
        
        # CHECK P-PAIR FIRST (hot keys here!)
        if node.valid_P and node.Px == key:
            found_node = node
            node.Qy += 1  # Increment priority
            break
        
        # Then check Q-pair (regular BST)
        comparisons += 1
        if node.Qx == key:
            found_node = node
            node.Qy += 1
            break
        elif key < node.Qx:
            node = node.left
        else:
            node = node.right
    
    # Phase 2: Update heap structure (if needed)
    if found_node:
        update_heap_property(found_node)
        # Worst-case: O(log n) delete + O(log n) insert
    
    return found_node, comparisons


def update_heap_property(node):
    # Nếu Qy tăng cao → có thể phải di chuyển P-pair
    new_priority = node.Qy
    
    # Case 1: Node đã là P-pair → kiểm tra với parent
    if node == node.parent.P:
        if new_priority > node.parent.parent.Py:
            # Delete P-pair, re-insert higher
            delete_P_pair(node)      # O(log n)
            insert_P_pair(node)      # O(log n)
    
    # Case 2: Node là Q-pair → có thể thành P-pair mới
    else:
        if new_priority > node.parent.Py:
            insert_P_pair(node)      # O(log n)
```

## Tại sao NHANH HƠN?

### So với AVL:
```
Scenario: 1000 routes, 90% traffic đến Google

AVL:
- Mỗi query: ~10 comparisons (log₂ 1000)
- Không học từ pattern
- Total: 1000 queries × 10 = 10,000 comparisons

AAPST (sau warm-up):
- Google ở P-pair của root → 1 comparison!
- Queries khác: ~10 comparisons
- Total: 900×1 + 100×10 = 1,900 comparisons
→ Tiết kiệm 81% năng lượng! ⚡
```

### So với Splay:
```
Scenario: Real-time packet forwarding, SLA < 1ms

Splay:
- Average: ~5 comparisons (rất tốt!)
- Worst-case: 1000 comparisons (O(n))
- 1 unlucky packet → 10ms → DROPPED ❌

AAPST:
- Average: ~6 comparisons (gần Splay)
- Worst-case: 4×log₂(1000) - 2 = 38 comparisons
- Guaranteed < 1ms → NO DROPS ✅
```

## Performance Summary:

| Metric              | AVL       | Splay         | AAPST           |
|---------------------|-----------|---------------|-----------------|
| **Worst-case**      | O(log n)  | **O(n)** ⚠️   | O(log n) ✅     |
| **Average (uniform)**| O(log n) | O(log n)      | ~2×O(log n)     |
| **Average (90-10)** | O(log n)  | ~O(1)         | ~O(1) ✅        |
| **Adaptivity**      | ❌ None   | ✅ Full       | ✅ Controlled   |
| **Predictable**     | ✅ Yes    | ❌ No         | ✅ Yes          |
| **Real-time safe**  | ✅ Yes    | ❌ No         | ✅ Yes          |

## Điểm mấu chốt:

### AAPST nhanh hơn AVL khi:
✅ Access distribution **non-uniform** (80-20, 90-10 rule)
✅ Hot keys chiếm majority of queries
✅ Cần minimize energy consumption

### AAPST tốt hơn Splay khi:
✅ Cần **strict deadline guarantees** (real-time, SLA)
✅ Cannot tolerate worst-case O(n)
✅ Mission-critical applications (space, medical, networking)

### AAPST = AVL's safety + Splay's adaptivity! 🎯
