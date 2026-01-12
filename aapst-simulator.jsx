import React, { useState, useEffect, useRef } from 'react';
import {
  Play, Pause, RotateCcw, Settings, Activity,
  Zap, Clock, TrendingUp, Info
} from 'lucide-react';

/* ============================================================================
 * AAPST NODE
 * ==========================================================================*/
class AAPSTNode {
  constructor(key) {
    this.Qx = key;      // BST key
    this.Qy = 0;        // access count

    this.Px = null;     // priority key
    this.Py = null;     // priority value
    this.validP = false;

    this.left = null;
    this.right = null;
    this.parent = null;
    this.height = 1;
  }
}

/* ============================================================================
 * AAPST TREE (paper-compliant)
 * ==========================================================================*/
class AAPSTTree {
  constructor() {
    this.root = null;
    this.totalComparisons = 0;
    this.queryHistory = [];
  }

  getHeight(n) {
    return n ? n.height : 0;
  }

  updateHeight(n) {
    if (n) {
      n.height = Math.max(this.getHeight(n.left), this.getHeight(n.right)) + 1;
    }
  }

  getBalance(n) {
    return n ? this.getHeight(n.left) - this.getHeight(n.right) : 0;
  }

  rotateRight(y) {
    const x = y.left;
    const T2 = x.right;

    x.right = y;
    y.left = T2;

    if (T2) T2.parent = y;
    x.parent = y.parent;
    y.parent = x;

    this.updateHeight(y);
    this.updateHeight(x);
    return x;
  }

  rotateLeft(x) {
    const y = x.right;
    const T2 = y.left;

    y.left = x;
    x.right = T2;

    if (T2) T2.parent = x;
    y.parent = x.parent;
    x.parent = y;

    this.updateHeight(x);
    this.updateHeight(y);
    return y;
  }

  balance(node) {
    this.updateHeight(node);
    const b = this.getBalance(node);

    if (b > 1) {
      if (this.getBalance(node.left) < 0)
        node.left = this.rotateLeft(node.left);
      return this.rotateRight(node);
    }

    if (b < -1) {
      if (this.getBalance(node.right) > 0)
        node.right = this.rotateRight(node.right);
      return this.rotateLeft(node);
    }
    return node;
  }

  insert(key) {
    this.root = this._insert(this.root, key, null);
  }

  _insert(node, key, parent) {
    if (!node) {
      const n = new AAPSTNode(key);
      n.parent = parent;
      return n;
    }
    if (key < node.Qx) node.left = this._insert(node.left, key, node);
    else if (key > node.Qx) node.right = this._insert(node.right, key, node);
    return this.balance(node);
  }

  search(key) {
    let node = this.root;
    let comparisons = 0;
    let found = null;
    let path = [];

    while (node) {
      path.push({ key: node.Qx });

      if (node.validP && node.Px === key) {
        comparisons++;
        found = node;
        break;
      }

      comparisons++;
      if (key === node.Qx) {
        found = node;
        break;
      } else if (key < node.Qx) node = node.left;
      else node = node.right;
    }

    if (found) {
      found.Qy++;
      this._propagatePriority(found);
    }

    this.totalComparisons += comparisons;
    this.queryHistory.push({ key, comparisons, path });
    return { comparisons, path };
  }

  _propagatePriority(node) {
    let cur = node;
    while (cur.parent) {
      if (!cur.parent.validP || node.Qy > cur.parent.Py) {
        cur.parent.Px = node.Qx;
        cur.parent.Py = node.Qy;
        cur.parent.validP = true;
      }
      cur = cur.parent;
    }
  }

  build(keys) {
    this.root = null;
    this.totalComparisons = 0;
    this.queryHistory = [];
    keys.forEach(k => this.insert(k));
  }

  getStats() {
    return {
      totalComparisons: this.totalComparisons,
      avgComparisons:
        this.queryHistory.length
          ? (this.totalComparisons / this.queryHistory.length).toFixed(2)
          : 0,
      maxComparisons:
        this.queryHistory.length
          ? Math.max(...this.queryHistory.map(q => q.comparisons))
          : 0,
      totalQueries: this.queryHistory.length
    };
  }

  serialize() {
    const nodes = [];
    const edges = [];

    const dfs = (n, x, y, dx) => {
      if (!n) return;
      nodes.push({
        id: n.Qx,
        Qx: n.Qx,
        Qy: n.Qy,
        Px: n.Px,
        Py: n.Py,
        validP: n.validP,
        x, y,
        isHot: n.Qy > 5
      });
      if (n.left) {
        edges.push({ from: n.Qx, to: n.left.Qx });
        dfs(n.left, x - dx, y + 80, dx * 0.6);
      }
      if (n.right) {
        edges.push({ from: n.Qx, to: n.right.Qx });
        dfs(n.right, x + dx, y + 80, dx * 0.6);
      }
    };
    dfs(this.root, 450, 60, 140);
    return { nodes, edges };
  }
}

/* ============================================================================
 * QUERY GENERATOR (fallback)
 * ==========================================================================*/
function generateQueries(n, m, p) {
  const out = [];
  for (let i = 0; i < m; i++) {
    if (Math.random() < p) {
      out.push(Math.max(1, Math.floor(Math.log2(1 / Math.random()))));
    } else {
      out.push(Math.floor(Math.random() * n) + 1);
    }
  }
  return out;
}

/* ============================================================================
 * MAIN COMPONENT
 * ==========================================================================*/
export default function AAPSTSimulator() {
  const [nRoutes, setNRoutes] = useState(30);
  const [pValue, setPValue] = useState(0.9);
  const [nPackets, setNPackets] = useState(100);
  const [speed, setSpeed] = useState(500);

  const [paperMode, setPaperMode] = useState(true);
  const [manualQueriesText, setManualQueriesText] = useState('');

  const [tree, setTree] = useState(null);
  const [queries, setQueries] = useState([]);
  const [idx, setIdx] = useState(0);
  const [running, setRunning] = useState(false);
  const [path, setPath] = useState([]);
  const [stats, setStats] = useState({});

  const timer = useRef(null);

  useEffect(() => {
    const t = new AAPSTTree();
    t.build(Array.from({ length: nRoutes }, (_, i) => i + 1));
    setTree(t);

    let qs;
    if (paperMode && manualQueriesText.trim()) {
      qs = manualQueriesText
        .split(',')
        .map(x => parseInt(x.trim()))
        .filter(x => !isNaN(x));
    } else {
      qs = generateQueries(nRoutes, nPackets, pValue);
    }
    setQueries(qs);
    setIdx(0);
    setPath([]);
    setStats({});
  }, [nRoutes, nPackets, pValue, paperMode, manualQueriesText]);

  useEffect(() => {
    if (running && idx < queries.length) {
      timer.current = setTimeout(() => {
        const r = tree.search(queries[idx]);
        setPath(r.path);
        setStats(tree.getStats());
        setIdx(i => i + 1);
      }, speed);
    } else setRunning(false);
    return () => clearTimeout(timer.current);
  }, [running, idx, queries, speed, tree]);

  const step = () => {
    if (idx < queries.length) {
      const r = tree.search(queries[idx]);
      setPath(r.path);
      setStats(tree.getStats());
      setIdx(i => i + 1);
    }
  };

  const reset = () => {
    setRunning(false);
    setIdx(0);
    setPath([]);
    const t = new AAPSTTree();
    t.build(Array.from({ length: nRoutes }, (_, i) => i + 1));
    setTree(t);
    setStats({});
  };

  const data = tree ? tree.serialize() : { nodes: [], edges: [] };

  return (
    <div style={{ padding: 20, color: '#fff', background: '#111' }}>
      <h2>AAPST Simulator — PAPER MODE</h2>

      <label>
        <input
          type="checkbox"
          checked={paperMode}
          onChange={() => setPaperMode(!paperMode)}
        /> Paper Mode (query-driven only)
      </label>

      {paperMode && (
        <textarea
          rows={3}
          value={manualQueriesText}
          onChange={e => setManualQueriesText(e.target.value)}
          placeholder="1,1,1,3,1,4,1"
          style={{ width: '100%', marginTop: 8 }}
        />
      )}

      <div style={{ marginTop: 10 }}>
        <button onClick={() => setRunning(!running)}>
          {running ? 'Pause' : 'Run'}
        </button>
        <button onClick={step}>Step</button>
        <button onClick={reset}>Reset</button>
      </div>

      <div style={{ marginTop: 10 }}>
        <b>Current query:</b> {queries[idx]}
      </div>

      <svg width={900} height={650}>
        {data.edges.map((e, i) => {
          const a = data.nodes.find(n => n.id === e.from);
          const b = data.nodes.find(n => n.id === e.to);
          return (
            <line
              key={i}
              x1={a.x} y1={a.y}
              x2={b.x} y2={b.y}
              stroke="#555"
            />
          );
        })}
        {data.nodes.map(n => (
          <g key={n.id}>
            <circle cx={n.x} cy={n.y} r={24} fill="#0af" />
            <text x={n.x} y={n.y + 4} textAnchor="middle" fontSize="11">
              Qx:{n.Qx}
            </text>
            <text x={n.x} y={n.y + 18} textAnchor="middle" fontSize="10">
              Qy:{n.Qy}
            </text>
            {n.validP && (
              <>
                <text x={n.x} y={n.y + 34} textAnchor="middle" fontSize="10" fill="#0f0">
                  Px:{n.Px}
                </text>
                <text x={n.x} y={n.y + 46} textAnchor="middle" fontSize="10" fill="#0f0">
                  Py:{n.Py}
                </text>
              </>
            )}
          </g>
        ))}
      </svg>

      <pre style={{ marginTop: 10 }}>
        {JSON.stringify(stats, null, 2)}
      </pre>
    </div>
  );
}