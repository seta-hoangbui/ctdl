# Phương Pháp Tạo Dữ Liệu Thử Nghiệm - AAPST Paper

## Tham số p - Mức độ Non-uniformity

Paper định nghĩa **p ∈ [0, 1]** để kiểm soát phân phối truy cập:

```
p = 0: Uniform distribution (mọi key có xác suất bằng nhau)
p = 1: Exponential distribution (một số key chiếm đa số queries)
0 < p < 1: Weighted mixture của cả hai
```

## Công thức tạo dữ liệu:

### Với p = 0 (Uniform):
```python
# Mọi key có probability = 1/n
def generate_query_uniform(keys):
    return random.choice(keys)  # Equal probability
```

### Với p = 1 (Exponential):
```python
# Key thứ i có probability ∝ 2^(-i)
def generate_query_exponential(keys):
    # Key 1: 50% queries
    # Key 2: 25% queries  
    # Key 3: 12.5% queries
    # Key 4: 6.25% queries
    # ...
    
    probabilities = [0.5^i for i in range(1, len(keys)+1)]
    probabilities = normalize(probabilities)
    return weighted_choice(keys, probabilities)
```

**Cơ sở khoa học**: Zipf's Law / Pareto Principle
- Trong thực tế: 20% keys → 80% queries
- Ví dụ:
  - Web traffic: Few websites (Google, Facebook) → majority of visits
  - Word frequency: "the", "and", "is" → 50% of English text
  - Network routes: Few destinations → majority of packets

### Với 0 < p < 1 (Mixed):
```python
def generate_query_mixed(keys, p):
    if random.random() < p:
        # p% queries: exponential
        return generate_query_exponential(keys)
    else:
        # (1-p)% queries: uniform
        return generate_query_uniform(keys)
```

## Kích thước bộ test trong paper:

| Dataset Size (n) | Number of Queries | p values tested   |
|------------------|-------------------|-------------------|
| 100              | 5,000,000        | 0, 0.25, 0.5, 0.75, 1.0 |
| 1,000            | 5,000,000        | 0, 0.25, 0.5, 0.75, 1.0 |
| 10,000           | 5,000,000        | 0, 0.25, 0.5, 0.75, 1.0 |
| 100,000          | 5,000,000        | 0, 0.25, 0.5, 0.75, 1.0 |

## Metrics đo lường:

### 1. Average comparisons per query:
```python
total_comparisons = 0
for query in queries:
    comparisons = tree.search(query)
    total_comparisons += comparisons

avg = total_comparisons / len(queries)
```

### 2. Worst-case comparisons:
```python
max_comparisons = 0
for sequence in divide_into_sequences(queries, sequence_size=5M):
    max_in_sequence = max(comparisons for each query in sequence)
    max_comparisons = max(max_comparisons, max_in_sequence)
```

### 3. Comparisons distribution:
```python
# Plot histogram của số comparisons
plt.hist(all_comparisons)
```

## Cơ sở khoa học:

### 1. Zipf Distribution:
```
Probability of rank k item: P(k) ∝ 1/k^s

Trong paper: s ≈ 1 (exponential)
→ Key 1: 50%
→ Key 2: 25%
→ Key 3: 12.5%
...
```

**Tại sao chọn Zipf?**
- Mô hình chính xác traffic patterns trong thực tế
- Được chứng minh trong nhiều domains:
  - Internet traffic [Breslau et al. 1999]
  - Database queries [IBM research]
  - File system access [Ousterhout 1985]

### 2. Heavy-tail Distribution:
```
Đặc điểm: "Long tail" - nhiều items ít được access

Trong routing:
- Top 10 routes: 90% traffic
- Remaining 990 routes: 10% traffic
```

### 3. Working Set Theory [Peter Denning, 1968]:
```
"Programs exhibit locality of reference"
→ Một tập nhỏ pages được access repetitively
→ AAPST tận dụng điều này!
```

## Validation của test methodology:

### Cross-validation với real-world data:
Paper không dùng real traces trực tiếp vì:
1. **Privacy**: Real IP routing data là sensitive
2. **Reproducibility**: Synthetic data → others có thể replicate
3. **Control**: Có thể adjust p để test edge cases

Nhưng distribution (Zipf) được **validate** với:
- Internet traffic studies (Cisco reports)
- DNS query logs (published research)
- CDN access patterns (Akamai data)

### Statistical significance:
```python
# Mỗi experiment:
- Run 10 times với random seeds khác nhau
- Report mean ± std deviation
- Ensure results are statistically significant
```

## Tổng kết phương pháp:

✅ **Scientifically grounded**: Dựa trên Zipf's Law (proven distribution)
✅ **Reproducible**: Clear parameters (p, n, query count)
✅ **Comprehensive**: Test từ uniform → extreme non-uniform
✅ **Realistic**: Mirrors real-world access patterns
✅ **Scalable**: Test từ n=100 → n=100,000

## Áp dụng cho Routing Table:

```python
# Real routing scenario:
n = 10,000 routes
p = 0.9  # 90% exponential (thực tế trong ISP)

# Top routes:
- Default gateway: 30% packets
- Popular CDN (Cloudflare, Google): 40% packets  
- Popular websites: 20% packets
- Long tail: 10% packets

→ Chính xác mô hình trong paper!
```
