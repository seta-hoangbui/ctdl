"""
AAPST vs AVL - Comprehensive Comparison
Batch experiments with multiple parameters
macOS compatible version (fixed rotate_left bug)
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# ============================================================================
# AVL TREE IMPLEMENTATION
# ============================================================================

class AVLNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    def __init__(self):
        self.root = None
        self.total_comparisons = 0
        self.query_log = []

    def height(self, node):
        return node.height if node else 0

    def balance(self, node):
        return self.height(node.left) - self.height(node.right) if node else 0

    def rotate_right(self, y):
        x = y.left
        T2 = x.right

        x.right = y
        y.left = T2

        y.height = max(self.height(y.left), self.height(y.right)) + 1
        x.height = max(self.height(x.left), self.height(x.right)) + 1
        return x

    def rotate_left(self, x):
        y = x.right
        T2 = y.left

        y.left = x
        x.right = T2

        x.height = max(self.height(x.left), self.height(x.right)) + 1
        y.height = max(self.height(y.left), self.height(y.right)) + 1
        return y

    def insert(self, root, key):
        if not root:
            return AVLNode(key)

        if key < root.key:
            root.left = self.insert(root.left, key)
        elif key > root.key:
            root.right = self.insert(root.right, key)
        else:
            return root

        root.height = max(self.height(root.left), self.height(root.right)) + 1
        balance = self.balance(root)

        if balance > 1:
            if key < root.left.key:
                return self.rotate_right(root)
            else:
                root.left = self.rotate_left(root.left)
                return self.rotate_right(root)

        if balance < -1:
            if key > root.right.key:
                return self.rotate_left(root)
            else:
                root.right = self.rotate_right(root.right)
                return self.rotate_left(root)

        return root

    def search(self, key):
        comparisons = 0
        node = self.root

        while node:
            comparisons += 1
            if key == node.key:
                self.total_comparisons += comparisons
                self.query_log.append(comparisons)
                return True, comparisons
            elif key < node.key:
                node = node.left
            else:
                node = node.right

        self.total_comparisons += comparisons
        self.query_log.append(comparisons)
        return False, comparisons

    def build(self, keys):
        for k in keys:
            self.root = self.insert(self.root, k)


# ============================================================================
# AAPST TREE (SIMPLIFIED EXPERIMENTAL VERSION)
# ============================================================================

class AAPSTNode:
    def __init__(self, key):
        self.Qx = key
        self.Qy = 0
        self.Px = None
        self.Py = None
        self.valid_P = False
        self.left = None
        self.right = None
        self.height = 1


class AAPSTTree:
    def __init__(self):
        self.root = None
        self.total_comparisons = 0
        self.query_log = []

    def height(self, node):
        return node.height if node else 0

    def balance(self, node):
        return self.height(node.left) - self.height(node.right) if node else 0

    def rotate_right(self, y):
        x = y.left
        T2 = x.right

        x.right = y
        y.left = T2

        y.height = max(self.height(y.left), self.height(y.right)) + 1
        x.height = max(self.height(x.left), self.height(x.right)) + 1
        return x

    def rotate_left(self, x):
        y = x.right
        T2 = y.left

        y.left = x
        x.right = T2

        x.height = max(self.height(x.left), self.height(x.right)) + 1
        y.height = max(self.height(y.left), self.height(y.right)) + 1
        return y

    def insert(self, root, key):
        if not root:
            return AAPSTNode(key)

        if key < root.Qx:
            root.left = self.insert(root.left, key)
        elif key > root.Qx:
            root.right = self.insert(root.right, key)
        else:
            return root

        root.height = max(self.height(root.left), self.height(root.right)) + 1
        balance = self.balance(root)

        if balance > 1:
            if key < root.left.Qx:
                return self.rotate_right(root)
            else:
                root.left = self.rotate_left(root.left)
                return self.rotate_right(root)

        if balance < -1:
            if key > root.right.Qx:
                return self.rotate_left(root)
            else:
                root.right = self.rotate_right(root.right)
                return self.rotate_left(root)

        return root

    def search(self, key):
        comparisons = 0
        node = self.root
        found = None

        while node:
            if node.valid_P and node.Px == key:
                comparisons += 1
                found = node
                break

            comparisons += 1
            if key == node.Qx:
                found = node
                break
            elif key < node.Qx:
                node = node.left
            else:
                node = node.right

        if found:
            found.Qy += 1
            self._update_p_pairs(found)

        self.total_comparisons += comparisons
        self.query_log.append(comparisons)
        return found is not None, comparisons

    def _update_p_pairs(self, node):
        current = node
        while True:
            parent = self._find_parent(self.root, current.Qx)
            if not parent:
                break
            if (not parent.valid_P) or node.Qy > parent.Py:
                parent.Px = node.Qx
                parent.Py = node.Qy
                parent.valid_P = True
            current = parent

    def _find_parent(self, root, key):
        if not root:
            return None
        if (root.left and root.left.Qx == key) or (root.right and root.right.Qx == key):
            return root
        if key < root.Qx:
            return self._find_parent(root.left, key)
        else:
            return self._find_parent(root.right, key)

    def build(self, keys):
        for k in keys:
            self.root = self.insert(self.root, k)


# ============================================================================
# DATA GENERATOR
# ============================================================================

def generate_queries(n_keys, n_queries, p):
    exp_probs = np.array([0.5 ** i for i in range(1, n_keys + 1)])
    exp_probs /= exp_probs.sum()

    queries = []
    for _ in range(n_queries):
        if np.random.rand() < p:
            queries.append(np.random.choice(range(1, n_keys + 1), p=exp_probs))
        else:
            queries.append(np.random.randint(1, n_keys + 1))
    return queries


# ============================================================================
# EXPERIMENTS
# ============================================================================

def run_experiment(n_routes, p, n_packets, n_runs=5):
    results = {"avl": [], "aapst": []}

    for _ in range(n_runs):
        keys = list(range(1, n_routes + 1))
        queries = generate_queries(n_routes, n_packets, p)

        avl = AVLTree()
        avl.build(keys)
        for q in queries:
            avl.search(q)

        aapst = AAPSTTree()
        aapst.build(keys)
        for q in queries:
            aapst.search(q)

        results["avl"].append(avl.total_comparisons / n_packets)
        results["aapst"].append(aapst.total_comparisons / n_packets)

    return {
        "avl_avg": np.mean(results["avl"]),
        "aapst_avg": np.mean(results["aapst"]),
        "savings": (np.mean(results["avl"]) - np.mean(results["aapst"])) / np.mean(results["avl"]) * 100
    }


def run_batch_experiments():
    n_routes = 50
    n_packets = 200
    p_values = [0, 0.25, 0.5, 0.75, 0.9, 1.0]

    rows = []
    print("=" * 70)
    print("AAPST vs AVL - Comprehensive Comparison")
    print("=" * 70)

    for p in p_values:
        print(f"Running p = {p}...", end=" ")
        res = run_experiment(n_routes, p, n_packets)
        rows.append({"p": p, **res})
        print(f"Done! Savings: {res['savings']:.1f}%")

    df = pd.DataFrame(rows)
    print("\nRESULTS SUMMARY")
    print(df.to_string(index=False))

    plt.figure(figsize=(8, 5))
    plt.plot(df["p"], df["avl_avg"], "o-", label="AVL")
    plt.plot(df["p"], df["aapst_avg"], "s-", label="AAPST")
    plt.xlabel("Non-uniformity (p)")
    plt.ylabel("Avg comparisons")
    plt.legend()
    plt.grid(True)

    plt.savefig("aapst_comparison.png", dpi=150, bbox_inches="tight")
    print("\n✅ Plot saved to aapst_comparison.png")
    plt.show()

    return df


if __name__ == "__main__":
    run_batch_experiments()