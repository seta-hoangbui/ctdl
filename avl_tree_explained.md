# AVL Tree - Cây Cân Bằng

## Đặc điểm chính:
- **Binary Search Tree** với điều kiện cân bằng: |height(left) - height(right)| ≤ 1
- Tự động cân bằng sau mỗi insert/delete bằng rotations
- **Worst-case**: O(log n) cho search, insert, delete

## Cấu trúc Node:
```
class AVLNode:
    key: Comparable
    left: AVLNode
    right: AVLNode
    height: int
```

## Ưu điểm:
✅ **Đảm bảo O(log n)** cho mọi thao tác
✅ **Dự đoán được** performance - quan trọng cho real-time systems
✅ Đơn giản, ổn định

## Nhược điểm:
❌ **Không thích nghi** với access pattern
❌ **Overhead cao** khi maintain balance (rotations sau mỗi update)
❌ **Không tối ưu** cho non-uniform access distribution

## Ví dụ: Routing Table
Nếu có 1000 routes, và route đến Google được query 50% thời gian:
- AVL vẫn cần ~10 comparisons mỗi lần (log₂ 1000 ≈ 10)
- **Không học** từ pattern → lãng phí năng lượng

## Performance:
| Operation | Best Case | Average Case | Worst Case |
|-----------|-----------|--------------|------------|
| Search    | O(log n)  | O(log n)     | O(log n)   |
| Insert    | O(log n)  | O(log n)     | O(log n)   |
| Delete    | O(log n)  | O(log n)     | O(log n)   |

**Số comparisons**: Luôn ~log₂(n), bất kể access pattern
