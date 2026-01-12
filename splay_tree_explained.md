# Splay Tree - Cây Tự Điều Chỉnh

## Đặc điểm chính:
- **Self-adjusting** BST không cần lưu balance information
- Mỗi lần access một node → **splay** (xoay) node đó lên root
- **Amortized** O(log n) nhưng **worst-case** có thể O(n)

## Cấu trúc Node:
```
class SplayNode:
    key: Comparable
    left: SplayNode
    right: SplayNode
    # Không cần height hay color như AVL/Red-Black
```

## Splay Operations:
Khi access node X, xoay lên root bằng:

### Zig (X là con của root):
```
    R              X
   /              / \
  X       →      A   R
 / \                / \
A   B              B   C
```

### Zig-Zig (X và parent cùng bên):
```
      G              X
     /              / \
    P              A   P
   /                  / \
  X          →       B   G
 / \                    / \
A   B                  C   D
```

### Zig-Zag (X và parent khác bên):
```
    G              X
   /              / \
  P              P   G
   \      →     / \ / \
    X          A B C  D
   / \
  B   C
```

## Ưu điểm:
✅ **Adaptive**: Frequently accessed items → gần root → fast access
✅ **Simple implementation**: Không cần maintain height/color
✅ **Amortized O(log n)**: Tốt cho sequence of operations
✅ **Working set property**: Tối ưu cho access patterns có locality

## Nhược điểm:
❌ **Worst-case O(n)**: Một query đơn lẻ có thể rất chậm
❌ **Không đảm bảo deadline**: Không thể dùng cho real-time systems
❌ **Overhead cao**: Mỗi access phải rotate → nhiều pointer updates

## Vấn đề cho Routing Table:
Trong networking:
- **Packet loss** nếu lookup > timeout (thường 1ms)
- Splay có thể mất 100ms cho 1 unlucky packet → DROP!
- Không chấp nhận được cho mission-critical systems

## Performance:
| Operation | Best Case | Average Case | Worst Case     |
|-----------|-----------|--------------|----------------|
| Search    | O(1)      | O(log n)     | **O(n)** ⚠️    |
| Insert    | O(1)      | O(log n)     | **O(n)** ⚠️    |
| Delete    | O(1)      | O(log n)     | **O(n)** ⚠️    |

**Amortized**: Sequence of M operations = O(M log n) total
**Problem**: Một operation có thể mất O(n) → vi phạm SLA

## Ví dụ Worst-Case:
Insert keys theo thứ tự: 1, 2, 3, 4, ..., n
→ Tạo thành cây lệch (skewed tree)
→ Search cho key 1 cần O(n) rotations!
