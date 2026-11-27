import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import time
import random
import numpy as np

# ══════════════════════════════════════════════════════════════
#  Page Configuration
# ══════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="KnapsackIQ — Inventory Optimization",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ══════════════════════════════════════════════════════════════
#  Custom CSS for Premium UI
# ══════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
    --accent: #6366f1;
    --accent-soft: rgba(99,102,241,.12);
    --green: #10b981;
    --green-soft: rgba(16,185,129,.12);
    --blue: #3b82f6;
    --blue-soft: rgba(59,130,246,.12);
    --orange: #f59e0b;
    --orange-soft: rgba(245,158,11,.12);
    --purple: #8b5cf6;
    --red: #ef4444;
}

.stApp { font-family: 'Inter', sans-serif; }

/* Hero Section */
.hero-container {
    text-align: center;
    padding: 2rem 1rem 3rem;
    margin-bottom: 1rem;
}

.hero-badge {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: var(--accent);
    background: var(--accent-soft);
    border: 1px solid rgba(99,102,241,.25);
    padding: 5px 16px;
    border-radius: 999px;
    margin-bottom: 1rem;
}

.hero-title {
    font-size: 3rem;
    font-weight: 900;
    line-height: 1.1;
    margin-bottom: 1rem;
    letter-spacing: -0.02em;
}

.gradient-text {
    background: linear-gradient(135deg, #818cf8, #c084fc, #f472b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.hero-subtitle {
    font-size: 1.1rem;
    color: #9ca3af;
    max-width: 640px;
    margin: 0 auto 2rem;
    line-height: 1.7;
}

/* Stat Cards */
.stat-row { display: flex; justify-content: center; gap: 3rem; flex-wrap: wrap; }
.stat-item { text-align: center; }
.stat-value { font-size: 2rem; font-weight: 800; font-family: 'JetBrains Mono', monospace; }
.stat-label { font-size: 0.75rem; color: #9ca3af; text-transform: uppercase; letter-spacing: 0.08em; }

/* Algorithm Cards */
.algo-card {
    background: rgba(30,30,40,.5);
    border: 1px solid rgba(255,255,255,.06);
    border-radius: 16px;
    padding: 28px 24px;
    height: 100%;
    transition: all 0.3s ease;
    backdrop-filter: blur(10px);
}
.algo-card:hover {
    border-color: rgba(255,255,255,.12);
    box-shadow: 0 8px 32px rgba(0,0,0,.2);
    transform: translateY(-2px);
}
.algo-card.featured {
    border-color: rgba(99,102,241,.3);
    background: linear-gradient(135deg, rgba(99,102,241,.08), transparent);
}

.algo-icon {
    width: 44px; height: 44px;
    border-radius: 12px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 1.3rem;
    margin-bottom: 12px;
}
.icon-green { background: var(--green-soft); }
.icon-blue { background: var(--blue-soft); }
.icon-orange { background: var(--orange-soft); }
.icon-purple { background: rgba(139,92,246,.12); }

.algo-badge {
    display: inline-block;
    font-size: 0.65rem;
    font-weight: 700;
    padding: 2px 10px;
    border-radius: 999px;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-left: 8px;
    vertical-align: middle;
}
.badge-green { background: var(--green-soft); color: var(--green); }
.badge-blue { background: var(--blue-soft); color: var(--blue); }
.badge-orange { background: var(--orange-soft); color: var(--orange); }
.badge-purple { background: rgba(139,92,246,.12); color: var(--purple); }

.algo-title { font-size: 1.15rem; font-weight: 700; margin-bottom: 8px; }
.algo-desc { font-size: 0.88rem; color: #9ca3af; line-height: 1.6; margin-bottom: 16px; }

.algo-meta {
    display: flex; gap: 20px;
    padding-top: 16px;
    border-top: 1px solid rgba(255,255,255,.06);
    font-size: 0.78rem;
}
.meta-label { color: #666; text-transform: uppercase; letter-spacing: 0.05em; font-size: 0.68rem; }
.meta-val { font-weight: 600; font-family: 'JetBrains Mono', monospace; margin-top: 2px; }
.meta-yes { color: var(--green); }
.meta-no { color: var(--red); }

/* Result Cards */
.result-card {
    background: rgba(30,30,40,.6);
    border: 1px solid rgba(255,255,255,.06);
    border-radius: 14px;
    padding: 20px;
    text-align: center;
    position: relative;
    transition: all 0.25s ease;
}
.result-card.best {
    border-color: var(--green);
    background: linear-gradient(135deg, rgba(16,185,129,.08), transparent);
}
.result-label { font-size: 0.72rem; font-weight: 600; color: #888; text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 6px; }
.result-value { font-size: 1.75rem; font-weight: 800; font-family: 'JetBrains Mono', monospace; }
.result-sub { font-size: 0.78rem; color: #888; margin-top: 4px; }
.best-tag {
    position: absolute; top: 8px; right: 10px;
    font-size: 0.6rem; font-weight: 700;
    background: var(--green); color: white;
    padding: 2px 8px; border-radius: 999px;
}

/* Section Headers */
.section-tag {
    display: inline-block;
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--accent);
    background: var(--accent-soft);
    padding: 4px 14px;
    border-radius: 999px;
    margin-bottom: 10px;
}

.section-title {
    font-size: 2rem;
    font-weight: 800;
    line-height: 1.2;
    margin-bottom: 8px;
}

.section-desc {
    font-size: 1rem;
    color: #9ca3af;
    margin-bottom: 2rem;
}

/* Warning / Info Banners */
.warn-banner {
    background: var(--orange-soft);
    border: 1px solid rgba(245,158,11,.2);
    border-radius: 12px;
    padding: 16px 20px;
    margin: 10px 0;
    display: flex;
    align-items: flex-start;
    gap: 12px;
    font-size: 0.9rem;
}

.success-banner {
    background: var(--green-soft);
    border: 1px solid rgba(16,185,129,.2);
    border-radius: 12px;
    padding: 16px 20px;
    margin: 10px 0;
    font-size: 0.9rem;
}

/* Code Block */
.code-block {
    background: #0d0d14;
    border: 1px solid rgba(255,255,255,.06);
    border-radius: 12px;
    padding: 20px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.82rem;
    line-height: 1.7;
    overflow-x: auto;
    white-space: pre;
    color: #c8c8d8;
}

/* Math Block */
.math-block {
    background: var(--accent-soft);
    border-left: 3px solid var(--accent);
    padding: 14px 20px;
    border-radius: 0 8px 8px 0;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.92rem;
    margin: 10px 0;
}

/* Counter Example */
.counter-box {
    background: var(--orange-soft);
    border: 1px solid rgba(245,158,11,.2);
    border-radius: 12px;
    padding: 20px;
    margin: 10px 0;
}

/* DP Table */
.dp-cell {
    width: 48px; height: 36px;
    text-align: center;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.78rem;
}

/* Complexity Table */
.complexity-table { width: 100%; border-collapse: collapse; font-size: 0.85rem; }
.complexity-table th { text-align: left; padding: 10px 14px; font-weight: 600; border-bottom: 2px solid rgba(255,255,255,.08); }
.complexity-table td { padding: 10px 14px; border-bottom: 1px solid rgba(255,255,255,.06); }

/* Hide streamlit defaults */
#MainMenu { visibility: hidden; }
header { visibility: hidden; }
footer { visibility: hidden; }
.stDeployButton { display: none; }

/* Smooth tab transitions */
.stTabs [data-baseweb="tab-list"] { gap: 4px; }
.stTabs [data-baseweb="tab"] {
    border-radius: 10px !important;
    padding: 8px 20px !important;
    font-weight: 600 !important;
}

/* Better dataframe */
.stDataFrame { border-radius: 12px; overflow: hidden; }

/* Metric styling */
[data-testid="stMetric"] {
    background: rgba(30,30,40,.5);
    border: 1px solid rgba(255,255,255,.06);
    border-radius: 14px;
    padding: 16px 20px;
}

div[data-testid="stMetricValue"] > div {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.8rem;
    font-weight: 800;
}
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
#  Algorithm Implementations
# ══════════════════════════════════════════════════════════════

def greedy_fractional(items: list[dict], capacity: float) -> dict:
    """Greedy Fractional Knapsack — items can be split."""
    t0 = time.perf_counter()

    sorted_items = sorted(
        [dict(**item, ratio=item["profit"] / item["weight"], idx=i) for i, item in enumerate(items)],
        key=lambda x: x["ratio"],
        reverse=True,
    )

    remaining = capacity
    total_profit = 0.0
    total_weight = 0.0
    selections = []

    for item in sorted_items:
        if remaining <= 0:
            selections.append({**item, "fraction": 0.0, "taken": False, "partial": False})
            continue

        if item["weight"] <= remaining:
            remaining -= item["weight"]
            total_profit += item["profit"]
            total_weight += item["weight"]
            selections.append({**item, "fraction": 1.0, "taken": True, "partial": False})
        else:
            frac = remaining / item["weight"]
            total_profit += item["profit"] * frac
            total_weight += remaining
            selections.append({**item, "fraction": frac, "taken": True, "partial": True})
            remaining = 0

    elapsed = (time.perf_counter() - t0) * 1000

    return {
        "algorithm": "Greedy Fractional",
        "total_profit": round(total_profit, 2),
        "total_weight": round(total_weight, 2),
        "capacity": capacity,
        "selections": selections,
        "time_ms": round(elapsed, 3),
    }


def dp_01_knapsack(items: list[dict], capacity: int) -> dict:
    """Dynamic Programming 0/1 Knapsack — items are indivisible."""
    t0 = time.perf_counter()
    n = len(items)
    W = int(capacity)

    dp = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        wi = items[i - 1]["weight"]
        pi = items[i - 1]["profit"]
        for w in range(W + 1):
            if wi <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - wi] + pi)
            else:
                dp[i][w] = dp[i - 1][w]

    # Backtrack
    selected = [False] * n
    w = W
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected[i - 1] = True
            w -= items[i - 1]["weight"]

    total_profit = dp[n][W]
    total_weight = sum(items[i]["weight"] for i in range(n) if selected[i])
    elapsed = (time.perf_counter() - t0) * 1000

    return {
        "algorithm": "DP 0/1",
        "total_profit": total_profit,
        "total_weight": total_weight,
        "capacity": capacity,
        "selected": selected,
        "dp_table": dp,
        "time_ms": round(elapsed, 3),
    }


def greedy_01_knapsack(items: list[dict], capacity: float) -> dict:
    """Greedy 0/1 Heuristic — no splitting, often suboptimal."""
    t0 = time.perf_counter()

    sorted_items = sorted(
        [dict(**item, ratio=item["profit"] / item["weight"], idx=i) for i, item in enumerate(items)],
        key=lambda x: x["ratio"],
        reverse=True,
    )

    remaining = capacity
    total_profit = 0
    total_weight = 0
    selected_indices = set()

    for item in sorted_items:
        if item["weight"] <= remaining:
            remaining -= item["weight"]
            total_profit += item["profit"]
            total_weight += item["weight"]
            selected_indices.add(item["idx"])

    selected = [i in selected_indices for i in range(len(items))]
    elapsed = (time.perf_counter() - t0) * 1000

    return {
        "algorithm": "Greedy 0/1",
        "total_profit": total_profit,
        "total_weight": total_weight,
        "capacity": capacity,
        "selected": selected,
        "time_ms": round(elapsed, 3),
    }


def generate_random_items(n, max_weight=100, max_profit=500):
    return [
        {"name": f"Item_{i+1}", "weight": random.randint(1, max_weight), "profit": random.randint(1, max_profit)}
        for i in range(n)
    ]


def run_benchmark(sizes, cap_factor=50):
    results = []
    for n in sizes:
        items = generate_random_items(n)
        capacity = int(cap_factor * n / 2)

        gf = greedy_fractional(items, capacity)
        g01 = greedy_01_knapsack(items, capacity)

        dp_result = None
        if n * capacity < 50_000_000:
            dp_result = dp_01_knapsack(items, capacity)

        results.append({
            "n": n,
            "capacity": capacity,
            "gf_time": gf["time_ms"],
            "gf_profit": gf["total_profit"],
            "dp_time": dp_result["time_ms"] if dp_result else None,
            "dp_profit": dp_result["total_profit"] if dp_result else None,
            "g01_time": g01["time_ms"],
            "g01_profit": g01["total_profit"],
        })
    return results


# ══════════════════════════════════════════════════════════════
#  Session State Initialization
# ══════════════════════════════════════════════════════════════
if "products" not in st.session_state:
    st.session_state.products = []
if "results" not in st.session_state:
    st.session_state.results = None

SAMPLE_PRODUCTS = [
    {"name": "Laptop", "weight": 10, "profit": 600},
    {"name": "Camera", "weight": 20, "profit": 1000},
    {"name": "Headphones", "weight": 30, "profit": 1200},
    {"name": "Smartphone", "weight": 5, "profit": 450},
    {"name": "Tablet", "weight": 15, "profit": 750},
    {"name": "Speaker", "weight": 8, "profit": 350},
    {"name": "Monitor", "weight": 25, "profit": 900},
    {"name": "Keyboard", "weight": 3, "profit": 150},
]

# ══════════════════════════════════════════════════════════════
#  Sidebar
# ══════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("## 📦 KnapsackIQ")
    st.caption("DAA · Project 5")
    st.divider()

    page = st.radio(
        "Navigate",
        ["🏠 Home", "⚡ Optimizer", "👁️ Visualize DP", "📊 Benchmark", "📖 Theory"],
        label_visibility="collapsed",
    )
    st.divider()
    st.markdown(
        """
        <div style="font-size:0.78rem;color:#888;line-height:1.6">
        <strong>Algorithms:</strong><br>
        1. Greedy Fractional<br>
        2. DP 0/1 Knapsack<br>
        3. Greedy 0/1 Heuristic<br>
        4. Scalability Benchmark
        </div>
        """,
        unsafe_allow_html=True,
    )


# ══════════════════════════════════════════════════════════════
#  🏠 HOME PAGE
# ══════════════════════════════════════════════════════════════
if page == "🏠 Home":
    # Hero
    st.markdown(
        """
        <div class="hero-container">
            <div class="hero-badge">DAA · Project 5</div>
            <h1 class="hero-title">
                Intelligent <span class="gradient-text">Inventory</span><br>Management System
            </h1>
            <p class="hero-subtitle">
                Maximize warehouse profit with Knapsack Optimization — comparing Greedy,
                Dynamic Programming, and Heuristic approaches with real-time interactive visualizations.
            </p>
            <div class="stat-row">
                <div class="stat-item">
                    <div class="stat-value">3</div>
                    <div class="stat-label">Algorithms</div>
                </div>
                <div class="stat-item">
                    <div class="stat-value" style="color: var(--accent);">100%</div>
                    <div class="stat-label">Interactive</div>
                </div>
                <div class="stat-item">
                    <div class="stat-value">O(nW)</div>
                    <div class="stat-label">DP Optimal</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Algorithm Cards
    st.markdown('<div class="section-tag">Approaches</div>', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">Four Powerful <span class="gradient-text">Strategies</span></h2>', unsafe_allow_html=True)
    st.markdown('<p class="section-desc">Each approach offers unique trade-offs between optimality, speed, and flexibility.</p>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown(
            """
            <div class="algo-card">
                <div class="algo-icon icon-green">🔧</div>
                <span class="algo-badge badge-green">Optimal for Fractional</span>
                <div class="algo-title">Greedy Fractional</div>
                <div class="algo-desc">Sort by profit/weight ratio, greedily pick items. Can take fractions of the last item.</div>
                <div class="algo-meta">
                    <div><div class="meta-label">Time</div><div class="meta-val">O(n log n)</div></div>
                    <div><div class="meta-label">Space</div><div class="meta-val">O(n)</div></div>
                    <div><div class="meta-label">Optimal?</div><div class="meta-val meta-yes">Yes ✓</div></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c2:
        st.markdown(
            """
            <div class="algo-card featured">
                <div style="text-align:right;font-size:0.65rem;font-weight:700;color:var(--accent);margin-bottom:8px;">★ RECOMMENDED</div>
                <div class="algo-icon icon-blue">🧩</div>
                <span class="algo-badge badge-blue">Optimal for 0/1</span>
                <div class="algo-title">Dynamic Programming</div>
                <div class="algo-desc">Build a table of optimal subproblems bottom-up. Guarantees maximum profit.</div>
                <div class="algo-meta">
                    <div><div class="meta-label">Time</div><div class="meta-val">O(nW)</div></div>
                    <div><div class="meta-label">Space</div><div class="meta-val">O(nW)</div></div>
                    <div><div class="meta-label">Optimal?</div><div class="meta-val meta-yes">Yes ✓</div></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c3:
        st.markdown(
            """
            <div class="algo-card">
                <div class="algo-icon icon-orange">⚠️</div>
                <span class="algo-badge badge-orange">Heuristic</span>
                <div class="algo-title">Greedy 0/1 Heuristic</div>
                <div class="algo-desc">Applies greedy to indivisible items — fast but often suboptimal. Shows why greedy fails.</div>
                <div class="algo-meta">
                    <div><div class="meta-label">Time</div><div class="meta-val">O(n log n)</div></div>
                    <div><div class="meta-label">Space</div><div class="meta-val">O(n)</div></div>
                    <div><div class="meta-label">Optimal?</div><div class="meta-val meta-no">No ✗</div></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c4:
        st.markdown(
            """
            <div class="algo-card">
                <div class="algo-icon icon-purple">📈</div>
                <span class="algo-badge badge-purple">Analysis</span>
                <div class="algo-title">Scalability Benchmark</div>
                <div class="algo-desc">Compare all algorithms head-to-head on varying inputs to see real performance differences.</div>
                <div class="algo-meta">
                    <div><div class="meta-label">Metric</div><div class="meta-val">Time (ms)</div></div>
                    <div><div class="meta-label">Range</div><div class="meta-val">10–5000</div></div>
                    <div><div class="meta-label">Charts</div><div class="meta-val">Live 📊</div></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# ══════════════════════════════════════════════════════════════
#  ⚡ OPTIMIZER PAGE
# ══════════════════════════════════════════════════════════════
elif page == "⚡ Optimizer":
    st.markdown('<div class="section-tag">Interactive</div>', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">Inventory <span class="gradient-text">Optimizer</span></h2>', unsafe_allow_html=True)
    st.markdown('<p class="section-desc">Add your products, set the warehouse capacity, and let the algorithms find the best selection.</p>', unsafe_allow_html=True)

    # ── Input Section ──
    col_cap, col_sample, col_clear = st.columns([2, 1, 1])
    with col_cap:
        capacity = st.number_input("🏭 Warehouse Capacity (kg)", min_value=1, max_value=100000, value=50, step=1)
    with col_sample:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("📥 Load Sample Data", use_container_width=True):
            st.session_state.products = [dict(**p) for p in SAMPLE_PRODUCTS]
            st.rerun()
    with col_clear:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🗑️ Clear All", use_container_width=True):
            st.session_state.products = []
            st.session_state.results = None
            st.rerun()

    # Add product form
    st.markdown("#### ➕ Add Product")
    fc1, fc2, fc3, fc4 = st.columns([3, 1.5, 1.5, 1])
    with fc1:
        p_name = st.text_input("Product Name", placeholder="e.g., Laptop", label_visibility="collapsed")
    with fc2:
        p_weight = st.number_input("Weight (kg)", min_value=1, max_value=100000, value=10, label_visibility="collapsed")
    with fc3:
        p_profit = st.number_input("Profit (₹)", min_value=1, max_value=10000000, value=500, label_visibility="collapsed")
    with fc4:
        if st.button("➕ Add", use_container_width=True):
            name = p_name.strip() if p_name.strip() else f"Product {len(st.session_state.products) + 1}"
            st.session_state.products.append({"name": name, "weight": p_weight, "profit": p_profit})
            st.rerun()

    # Product Table
    if st.session_state.products:
        st.markdown("#### 📋 Current Inventory")
        df = pd.DataFrame(st.session_state.products)
        df.index = range(1, len(df) + 1)
        df.index.name = "#"
        df["ratio (₹/kg)"] = (df["profit"] / df["weight"]).round(2)
        df.columns = ["Product", "Weight (kg)", "Profit (₹)", "Ratio (₹/kg)"]

        st.dataframe(df, use_container_width=True, height=min(400, 60 + len(df) * 36))

        # Delete a product
        col_del, col_run = st.columns([1, 2])
        with col_del:
            del_idx = st.number_input("Delete row #", min_value=1, max_value=len(st.session_state.products), value=1, step=1)
            if st.button("🗑️ Delete This Product"):
                st.session_state.products.pop(del_idx - 1)
                st.rerun()

        with col_run:
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("⚡ Run All Algorithms", type="primary", use_container_width=True):
                items = st.session_state.products
                gf = greedy_fractional(items, capacity)
                dp = dp_01_knapsack(items, int(capacity))
                g01 = greedy_01_knapsack(items, capacity)
                st.session_state.results = {"gf": gf, "dp": dp, "g01": g01, "items": items, "capacity": capacity}
                st.rerun()
    else:
        st.info("📦 No products added yet. Add products above or click **Load Sample Data**.")

    # ── Results ──
    if st.session_state.results:
        r = st.session_state.results
        gf, dp, g01 = r["gf"], r["dp"], r["g01"]
        items = r["items"]

        st.divider()
        st.markdown("### ✅ Optimization Results")

        profits = [gf["total_profit"], dp["total_profit"], g01["total_profit"]]
        max_profit = max(profits)

        # Summary cards
        rc1, rc2, rc3 = st.columns(3)
        with rc1:
            best_tag = '<span class="best-tag">BEST</span>' if gf["total_profit"] == max_profit else ""
            best_cls = " best" if gf["total_profit"] == max_profit else ""
            st.markdown(
                f"""<div class="result-card{best_cls}">{best_tag}
                    <div class="result-label">Greedy Fractional</div>
                    <div class="result-value" style="color:var(--green)">₹{gf['total_profit']:,.2f}</div>
                    <div class="result-sub">{gf['total_weight']} kg · {gf['time_ms']} ms</div>
                </div>""",
                unsafe_allow_html=True,
            )
        with rc2:
            best_tag = '<span class="best-tag">BEST 0/1</span>' if dp["total_profit"] == max_profit else ""
            best_cls = " best" if dp["total_profit"] == max_profit else ""
            st.markdown(
                f"""<div class="result-card{best_cls}">{best_tag}
                    <div class="result-label">DP 0/1 Knapsack</div>
                    <div class="result-value" style="color:var(--blue)">₹{dp['total_profit']:,}</div>
                    <div class="result-sub">{dp['total_weight']} kg · {dp['time_ms']} ms</div>
                </div>""",
                unsafe_allow_html=True,
            )
        with rc3:
            best_tag = '<span class="best-tag">BEST</span>' if g01["total_profit"] == max_profit else ""
            best_cls = " best" if g01["total_profit"] == max_profit else ""
            st.markdown(
                f"""<div class="result-card{best_cls}">{best_tag}
                    <div class="result-label">Greedy 0/1 Heuristic</div>
                    <div class="result-value" style="color:var(--orange)">₹{g01['total_profit']:,}</div>
                    <div class="result-sub">{g01['total_weight']} kg · {g01['time_ms']} ms</div>
                </div>""",
                unsafe_allow_html=True,
            )

        st.markdown("")

        # Detailed tabs
        tab_gf, tab_dp, tab_g01, tab_cmp = st.tabs(["🟢 Greedy Fractional", "🔵 DP 0/1", "🟠 Greedy 0/1", "📊 Compare"])

        # ── Greedy Fractional Tab ──
        with tab_gf:
            sel_data = []
            for s in gf["selections"]:
                frac_text = f"{s['fraction']*100:.1f}%" if s["taken"] else "0%"
                earned = s["profit"] * s["fraction"]
                sel_data.append({
                    "Product": s["name"],
                    "Weight": s["weight"],
                    "Profit": s["profit"],
                    "Ratio": round(s["ratio"], 2),
                    "Fraction": frac_text,
                    "Earned (₹)": round(earned, 2),
                    "Status": "✅ Full" if (s["taken"] and not s["partial"]) else ("🔶 Partial" if s["partial"] else "❌ Skip"),
                })
            st.dataframe(pd.DataFrame(sel_data), use_container_width=True, hide_index=True)

            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Total Profit", f"₹{gf['total_profit']:,.2f}")
            m2.metric("Total Weight", f"{gf['total_weight']} kg")
            m3.metric("Utilization", f"{gf['total_weight']/gf['capacity']*100:.1f}%")
            m4.metric("Time", f"{gf['time_ms']} ms")

        # ── DP Tab ──
        with tab_dp:
            dp_data = []
            for i, item in enumerate(items):
                dp_data.append({
                    "Product": item["name"],
                    "Weight": item["weight"],
                    "Profit": item["profit"],
                    "Ratio": round(item["profit"] / item["weight"], 2),
                    "Status": "✅ Selected" if dp["selected"][i] else "❌ Skipped",
                })
            st.dataframe(pd.DataFrame(dp_data), use_container_width=True, hide_index=True)

            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Optimal Profit", f"₹{dp['total_profit']:,}")
            m2.metric("Total Weight", f"{dp['total_weight']} kg")
            m3.metric("Utilization", f"{dp['total_weight']/dp['capacity']*100:.1f}%")
            m4.metric("Time", f"{dp['time_ms']} ms")

        # ── Greedy 0/1 Tab ──
        with tab_g01:
            is_suboptimal = g01["total_profit"] < dp["total_profit"]
            if is_suboptimal:
                loss = dp["total_profit"] - g01["total_profit"]
                pct = (1 - g01["total_profit"] / dp["total_profit"]) * 100
                st.markdown(
                    f"""<div class="warn-banner">
                        ⚠️ <div><strong style="color:var(--orange)">Suboptimal Result!</strong><br>
                        Greedy earned ₹{g01['total_profit']:,} vs DP optimal ₹{dp['total_profit']:,}
                        — a loss of <strong style="color:var(--red)">₹{loss:,}</strong> ({pct:.1f}% less).</div>
                    </div>""",
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    '<div class="success-banner">✅ <strong>Matches Optimal!</strong> In this case, greedy finds the same solution as DP.</div>',
                    unsafe_allow_html=True,
                )

            g01_data = []
            for i, item in enumerate(items):
                g01_data.append({
                    "Product": item["name"],
                    "Weight": item["weight"],
                    "Profit": item["profit"],
                    "Ratio": round(item["profit"] / item["weight"], 2),
                    "Status": "✅ Selected" if g01["selected"][i] else "❌ Skipped",
                })
            st.dataframe(pd.DataFrame(g01_data), use_container_width=True, hide_index=True)

            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Greedy Profit", f"₹{g01['total_profit']:,}")
            m2.metric("Total Weight", f"{g01['total_weight']} kg")
            m3.metric("Wasted Cap", f"{int(g01['capacity'] - g01['total_weight'])} kg")
            m4.metric("Time", f"{g01['time_ms']} ms")

        # ── Compare Tab ──
        with tab_cmp:
            # Profit comparison
            fig_profit = go.Figure()
            algos = ["Greedy Fractional", "DP 0/1", "Greedy 0/1"]
            profit_vals = [gf["total_profit"], dp["total_profit"], g01["total_profit"]]
            colors = ["#10b981", "#3b82f6", "#f59e0b"]

            fig_profit.add_trace(go.Bar(
                x=algos, y=profit_vals,
                marker_color=colors,
                text=[f"₹{v:,.0f}" for v in profit_vals],
                textposition="auto",
                textfont=dict(size=14, family="JetBrains Mono"),
            ))
            fig_profit.update_layout(
                title="💰 Profit Comparison",
                yaxis_title="Profit (₹)",
                template="plotly_dark",
                height=380,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(family="Inter"),
            )
            st.plotly_chart(fig_profit, use_container_width=True)

            # Weight utilization
            weight_vals = [gf["total_weight"], dp["total_weight"], g01["total_weight"]]
            fig_weight = go.Figure()
            for i, (algo, wt) in enumerate(zip(algos, weight_vals)):
                fig_weight.add_trace(go.Bar(
                    name=algo,
                    x=[algo],
                    y=[wt],
                    marker_color=colors[i],
                    text=[f"{wt}/{int(capacity)} kg"],
                    textposition="auto",
                ))
            fig_weight.add_hline(y=capacity, line_dash="dash", line_color="white", opacity=0.3,
                                 annotation_text=f"Capacity = {int(capacity)} kg")
            fig_weight.update_layout(
                title="⚖️ Weight Utilization",
                yaxis_title="Weight (kg)",
                template="plotly_dark",
                height=350,
                showlegend=False,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(family="Inter"),
            )
            st.plotly_chart(fig_weight, use_container_width=True)

            # Time comparison
            time_vals = [gf["time_ms"], dp["time_ms"], g01["time_ms"]]
            fig_time = go.Figure()
            fig_time.add_trace(go.Bar(
                x=algos, y=time_vals,
                marker_color=colors,
                text=[f"{v:.3f} ms" for v in time_vals],
                textposition="auto",
                textfont=dict(size=13, family="JetBrains Mono"),
            ))
            fig_time.update_layout(
                title="⏱️ Execution Time",
                yaxis_title="Time (ms)",
                template="plotly_dark",
                height=350,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(family="Inter"),
            )
            st.plotly_chart(fig_time, use_container_width=True)


# ══════════════════════════════════════════════════════════════
#  👁️ VISUALIZE DP PAGE
# ══════════════════════════════════════════════════════════════
elif page == "👁️ Visualize DP":
    st.markdown('<div class="section-tag">Step-by-Step</div>', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">Algorithm <span class="gradient-text">Visualization</span></h2>', unsafe_allow_html=True)
    st.markdown('<p class="section-desc">Watch the DP table build and understand how the algorithm makes decisions at each cell.</p>', unsafe_allow_html=True)

    if st.session_state.results is None:
        st.warning("⚡ Run the **Optimizer** first to generate a DP table, then come back here.")
    else:
        r = st.session_state.results
        dp = r["dp"]
        items = r["items"]
        n = len(items)
        W = int(r["capacity"])

        if n > 15 or W > 80:
            st.warning(f"⚠️ Visualization is limited to ≤15 items and capacity ≤80. Current: {n} items, capacity {W}.")
        else:
            st.success(f"✅ Showing DP table for **{n} items**, capacity **{W} kg**")

            # Build DP table as heatmap
            dp_table = np.array(dp["dp_table"])

            # Find optimal path cells
            optimal_cells = set()
            w = W
            for i in range(n, 0, -1):
                if dp_table[i][w] != dp_table[i - 1][w]:
                    optimal_cells.add((i, w))
                    w -= items[i - 1]["weight"]

            # Create annotated heatmap
            row_labels = ["0 (none)"] + [f"{i+1} ({items[i]['name'][:10]})" for i in range(n)]
            col_labels = [str(w) for w in range(W + 1)]

            fig = go.Figure(data=go.Heatmap(
                z=dp_table,
                x=col_labels,
                y=row_labels,
                text=dp_table.astype(str),
                texttemplate="%{text}",
                textfont=dict(size=10, family="JetBrains Mono"),
                colorscale=[
                    [0.0, "#111118"],
                    [0.3, "#1e1b4b"],
                    [0.6, "#3730a3"],
                    [0.8, "#6366f1"],
                    [1.0, "#818cf8"],
                ],
                hovertemplate="Item: %{y}<br>Capacity: %{x}<br>Max Profit: %{z}<extra></extra>",
            ))

            # Highlight optimal path
            opt_x = []
            opt_y = []
            for (i, w) in optimal_cells:
                opt_x.append(col_labels[w])
                opt_y.append(row_labels[i])

            fig.add_trace(go.Scatter(
                x=opt_x, y=opt_y,
                mode="markers",
                marker=dict(size=18, color="rgba(16,185,129,0)", line=dict(width=3, color="#10b981")),
                name="Optimal Path",
                hovertemplate="✅ Item included<br>Capacity: %{x}<br>Row: %{y}<extra></extra>",
            ))

            fig.update_layout(
                title="🧩 DP Table — dp[i][w] = max profit using first i items with capacity w",
                xaxis_title="Capacity (w)",
                yaxis_title="Items (i)",
                template="plotly_dark",
                height=max(400, 60 + (n + 1) * 32),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(family="Inter"),
                yaxis=dict(autorange="reversed"),
            )
            st.plotly_chart(fig, use_container_width=True)

            # Legend
            lc1, lc2, lc3 = st.columns(3)
            lc1.markdown("🟣 **Darker** = lower profit")
            lc2.markdown("🔵 **Brighter** = higher profit")
            lc3.markdown("🟢 **Green rings** = optimal path (selected items)")

            st.divider()

            # Step-by-step explanation
            st.markdown("### 📝 Decision Trace")
            w = W
            for i in range(n, 0, -1):
                wi = items[i - 1]["weight"]
                pi = items[i - 1]["profit"]
                if dp_table[i][w] != dp_table[i - 1][w]:
                    st.markdown(
                        f"✅ **Item {i} ({items[i-1]['name']})** — weight={wi}, profit=₹{pi} → "
                        f"**INCLUDED** (dp[{i}][{w}] = dp[{i-1}][{w - wi}] + {pi} = {dp_table[i][w]})"
                    )
                    w -= wi
                else:
                    st.markdown(
                        f"❌ ~~Item {i} ({items[i-1]['name']})~~ — weight={wi}, profit=₹{pi} → "
                        f"EXCLUDED (dp[{i}][{w}] = dp[{i-1}][{w}] = {dp_table[i][w]})"
                    )

            st.markdown(f"**🎯 Final Answer: dp[{n}][{W}] = ₹{dp_table[n][W]:,}**")


# ══════════════════════════════════════════════════════════════
#  📊 BENCHMARK PAGE
# ══════════════════════════════════════════════════════════════
elif page == "📊 Benchmark":
    st.markdown('<div class="section-tag">Performance</div>', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">Scalability <span class="gradient-text">Benchmark</span></h2>', unsafe_allow_html=True)
    st.markdown('<p class="section-desc">Run all algorithms on progressively larger inputs to compare execution time and solution quality.</p>', unsafe_allow_html=True)

    bc1, bc2 = st.columns(2)
    with bc1:
        sizes_str = st.text_input("Item Sizes (comma-separated)", value="10,50,100,500,1000,2000")
    with bc2:
        cap_factor = st.number_input("Capacity Factor", min_value=10, max_value=200, value=50,
                                      help="Capacity = factor × n / 2")

    if st.button("🚀 Run Benchmark", type="primary", use_container_width=True):
        sizes = [int(s.strip()) for s in sizes_str.split(",") if s.strip().isdigit()]
        if not sizes:
            st.error("Enter valid comma-separated sizes.")
        else:
            with st.spinner("⏳ Running benchmark... this may take a moment for large inputs."):
                results = run_benchmark(sizes, cap_factor)

            st.success("✅ Benchmark complete!")

            # Data
            df_bench = pd.DataFrame(results)

            # Time chart
            fig_time = go.Figure()
            fig_time.add_trace(go.Scatter(
                x=df_bench["n"], y=df_bench["gf_time"],
                name="Greedy Fractional", mode="lines+markers",
                line=dict(color="#10b981", width=3),
                marker=dict(size=8),
            ))
            fig_time.add_trace(go.Scatter(
                x=df_bench["n"], y=df_bench["dp_time"],
                name="DP 0/1", mode="lines+markers",
                line=dict(color="#3b82f6", width=3),
                marker=dict(size=8),
                connectgaps=False,
            ))
            fig_time.add_trace(go.Scatter(
                x=df_bench["n"], y=df_bench["g01_time"],
                name="Greedy 0/1", mode="lines+markers",
                line=dict(color="#f59e0b", width=3),
                marker=dict(size=8),
            ))
            fig_time.update_layout(
                title="⏱️ Execution Time vs Input Size",
                xaxis_title="Number of Items (n)",
                yaxis_title="Time (ms)",
                template="plotly_dark",
                height=450,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(family="Inter"),
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="center", x=0.5),
            )
            st.plotly_chart(fig_time, use_container_width=True)

            # Profit chart
            fig_profit = go.Figure()
            fig_profit.add_trace(go.Bar(name="Greedy Fractional", x=[f"n={r['n']}" for r in results],
                                        y=df_bench["gf_profit"], marker_color="rgba(16,185,129,.75)"))
            dp_profits = [r["dp_profit"] if r["dp_profit"] is not None else 0 for r in results]
            fig_profit.add_trace(go.Bar(name="DP 0/1", x=[f"n={r['n']}" for r in results],
                                        y=dp_profits, marker_color="rgba(59,130,246,.75)"))
            fig_profit.add_trace(go.Bar(name="Greedy 0/1", x=[f"n={r['n']}" for r in results],
                                        y=df_bench["g01_profit"], marker_color="rgba(245,158,11,.75)"))
            fig_profit.update_layout(
                title="💰 Profit Comparison Across Sizes",
                xaxis_title="Input Size",
                yaxis_title="Total Profit (₹)",
                barmode="group",
                template="plotly_dark",
                height=420,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(family="Inter"),
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="center", x=0.5),
            )
            st.plotly_chart(fig_profit, use_container_width=True)

            # Results table
            st.markdown("### 📋 Detailed Results")
            display_df = pd.DataFrame([{
                "n (items)": r["n"],
                "Capacity": f'{r["capacity"]:,}',
                "Greedy Frac (ms)": r["gf_time"],
                "Greedy Frac Profit": f'₹{r["gf_profit"]:,.0f}',
                "DP 0/1 (ms)": r["dp_time"] if r["dp_time"] is not None else "Skipped",
                "DP 0/1 Profit": f'₹{r["dp_profit"]:,}' if r["dp_profit"] is not None else "Skipped",
                "Greedy 0/1 (ms)": r["g01_time"],
                "Greedy 0/1 Profit": f'₹{r["g01_profit"]:,}',
            } for r in results])
            st.dataframe(display_df, use_container_width=True, hide_index=True)


# ══════════════════════════════════════════════════════════════
#  📖 THEORY PAGE
# ══════════════════════════════════════════════════════════════
elif page == "📖 Theory":
    st.markdown('<div class="section-tag">Deep Dive</div>', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">Algorithm <span class="gradient-text">Theory</span></h2>', unsafe_allow_html=True)
    st.markdown('<p class="section-desc">Understand the mathematical foundations and recurrences behind each approach.</p>', unsafe_allow_html=True)

    t1, t2, t3, t4 = st.tabs(["🟢 Greedy Fractional", "🔵 DP 0/1 Knapsack", "🟠 Why Greedy Fails", "📊 Complexity"])

    with t1:
        st.markdown("### 🟢 Greedy — Fractional Knapsack")
        st.markdown("#### Key Insight")
        st.markdown("By sorting items in decreasing order of **profit-to-weight ratio**, greedily selecting items yields the optimal solution when items can be split.")

        st.markdown("#### Algorithm Steps")
        st.markdown("""
1. Compute ratio `rᵢ = pᵢ / wᵢ` for each item.
2. Sort items by `rᵢ` in **decreasing** order.
3. For each item in order: if it fits entirely, take it; otherwise take the fraction that fits.
        """)

        st.markdown("#### Pseudocode")
        st.code("""
FractionalKnapsack(items, W):
    sort items by pᵢ/wᵢ descending
    profit ← 0
    for each item i:
        if W ≥ wᵢ:
            take all of item i
            W ← W − wᵢ
            profit ← profit + pᵢ
        else:
            fraction ← W / wᵢ
            profit ← profit + pᵢ × fraction
            break
    return profit
        """, language="text")

        st.info("**Time Complexity:** O(n log n) for sorting  \n**Space Complexity:** O(n)")

    with t2:
        st.markdown("### 🔵 Dynamic Programming — 0/1 Knapsack")
        st.markdown("#### Recurrence Relation")
        st.markdown(
            '<div class="math-block">dp[i][w] = max( dp[i−1][w] , dp[i−1][w−wᵢ] + pᵢ )</div>',
            unsafe_allow_html=True,
        )
        st.markdown("Where `dp[i][w]` = maximum profit using the first `i` items with capacity `w`.")

        st.markdown("#### Base Cases")
        st.markdown("""
- `dp[0][w] = 0` for all w (no items → no profit)
- `dp[i][0] = 0` for all i (no capacity → no profit)
        """)

        st.markdown("#### Pseudocode")
        st.code("""
Knapsack01_DP(items, W):
    n ← |items|
    dp[0..n][0..W] ← 0
    for i ← 1 to n:
        for w ← 0 to W:
            if wᵢ ≤ w:
                dp[i][w] ← max(dp[i-1][w],
                               dp[i-1][w-wᵢ] + pᵢ)
            else:
                dp[i][w] ← dp[i-1][w]
    // Backtrack to find selected items
    return dp[n][W]
        """, language="text")

        st.info("**Time Complexity:** O(nW) — pseudo-polynomial  \n**Space Complexity:** O(nW) for the full table")

    with t3:
        st.markdown("### 🟠 Greedy 0/1 — Why It Fails")
        st.markdown("#### The Problem")
        st.markdown("Greedy takes whole items by best ratio but may leave capacity unused. A *lower-ratio but lighter* item combination can outperform it.")

        st.markdown("#### Classic Counter-Example")
        st.markdown(
            """
            <div class="counter-box">
                <p><strong>Capacity = 50 kg</strong></p>
                <table style="width:100%;border-collapse:collapse;margin:10px 0;font-size:0.88rem;">
                    <tr style="border-bottom:2px solid rgba(255,255,255,.1)">
                        <th style="padding:8px;text-align:center">Item</th>
                        <th style="padding:8px;text-align:center">Weight</th>
                        <th style="padding:8px;text-align:center">Profit</th>
                        <th style="padding:8px;text-align:center">Ratio</th>
                    </tr>
                    <tr style="border-bottom:1px solid rgba(255,255,255,.06)">
                        <td style="padding:8px;text-align:center">A</td><td style="text-align:center">10</td><td style="text-align:center">60</td><td style="text-align:center">6.0</td>
                    </tr>
                    <tr style="border-bottom:1px solid rgba(255,255,255,.06)">
                        <td style="padding:8px;text-align:center">B</td><td style="text-align:center">20</td><td style="text-align:center">100</td><td style="text-align:center">5.0</td>
                    </tr>
                    <tr>
                        <td style="padding:8px;text-align:center">C</td><td style="text-align:center">30</td><td style="text-align:center">120</td><td style="text-align:center">4.0</td>
                    </tr>
                </table>
                <p style="margin-top:12px"><strong>Greedy picks:</strong> A + B = ₹160 (30 kg, 20 kg wasted) ❌</p>
                <p><strong>Optimal (DP):</strong> B + C = ₹220 (50 kg, fully used) ✅</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("The greedy approach picks items A and B (highest ratios) but wastes 20 kg. The DP solution uses all 50 kg with B + C for ₹60 more profit.")

    with t4:
        st.markdown("### 📊 Complexity Comparison")
        comp_df = pd.DataFrame({
            "Algorithm": ["Greedy Fractional", "DP 0/1", "Greedy 0/1"],
            "Time": ["O(n log n)", "O(nW)", "O(n log n)"],
            "Space": ["O(n)", "O(nW)", "O(n)"],
            "Optimal?": ["✅ Yes", "✅ Yes", "❌ No"],
            "Item Splitting?": ["Allowed", "Not Allowed", "Not Allowed"],
        })
        st.dataframe(comp_df, use_container_width=True, hide_index=True)

        st.markdown("### 🎯 When to Use What?")
        st.markdown("""
| Scenario | Best Algorithm |
|----------|---------------|
| Goods can be divided (liquids, grains, stocks) | **Greedy Fractional** |
| Items are indivisible, optimal solution needed | **DP 0/1 Knapsack** |
| Quick estimate when speed matters more than accuracy | **Greedy 0/1 Heuristic** |
| Large-scale analysis and comparison | **Benchmark all three** |
        """)


# ══════════════════════════════════════════════════════════════
#  Footer
# ══════════════════════════════════════════════════════════════
st.divider()
st.markdown(
    """
    <div style="text-align:center;padding:1rem;color:#666;font-size:0.82rem;">
        <strong>📦 KnapsackIQ</strong> — DAA Project 5: Intelligent Inventory Management Using Knapsack Optimization<br>
        © 2026 · Design & Analysis of Algorithms
    </div>
    """,
    unsafe_allow_html=True,
)
