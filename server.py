"""
Intelligent Inventory Management Using Knapsack Optimization
Standalone Zero-Dependency Pure Python Web Application
"""
import http.server
import socketserver
import json
import time
import random
import webbrowser
import os
import sys

PORT = 8501

HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KnapsackIQ — Intelligent Inventory Management</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-0: #0a0a0f;
            --bg-1: #111118;
            --bg-2: #1a1a26;
            --surface-0: #161622;
            --surface-1: #1f1f2e;
            --surface-2: #28283c;
            --text-0: #f3f4f6;
            --text-1: #d1d5db;
            --text-2: #9ca3af;
            --accent: #6366f1;
            --accent-soft: rgba(99,102,241,0.15);
            --green: #10b981;
            --green-soft: rgba(16,185,129,0.15);
            --blue: #3b82f6;
            --blue-soft: rgba(59,130,246,0.15);
            --orange: #f59e0b;
            --orange-soft: rgba(245,158,11,0.15);
            --red: #ef4444;
            --border: rgba(255,255,255,0.08);
            --border-hover: rgba(255,255,255,0.18);
        }
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: 'Inter', sans-serif;
            background: var(--bg-0);
            color: var(--text-1);
            line-height: 1.6;
            padding-bottom: 80px;
        }
        .container { max-width: 1200px; margin: 0 auto; padding: 0 24px; }
        header {
            background: rgba(17,17,24,0.85);
            backdrop-filter: blur(12px);
            border-bottom: 1px solid var(--border);
            position: sticky; top: 0; z-index: 50;
            padding: 16px 0;
        }
        .header-content { display: flex; justify-content: space-between; align-items: center; }
        .logo { display: flex; align-items: center; gap: 10px; font-weight: 800; font-size: 1.25rem; color: #fff; }
        .tag { background: var(--accent-soft); color: var(--accent); font-size: 0.75rem; font-weight: 700; padding: 4px 10px; border-radius: 999px; }
        
        .hero { text-align: center; padding: 60px 0 40px; }
        .hero h1 { font-size: 2.8rem; font-weight: 900; color: #fff; line-height: 1.2; margin-bottom: 16px; }
        .gradient-text { background: linear-gradient(135deg, #818cf8, #c084fc, #f472b6); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        .hero p { color: var(--text-2); font-size: 1.1rem; max-width: 650px; margin: 0 auto 30px; }

        .cards-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 20px; margin-bottom: 40px; }
        .card {
            background: var(--surface-0);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 24px;
            transition: all 0.25s ease;
        }
        .card:hover { border-color: var(--border-hover); transform: translateY(-2px); }
        .card-icon { font-size: 1.8rem; margin-bottom: 12px; }
        .card-title { font-weight: 700; color: #fff; font-size: 1.1rem; margin-bottom: 6px; }
        .card-desc { font-size: 0.85rem; color: var(--text-2); line-height: 1.5; margin-bottom: 14px; }
        .card-meta { display: flex; justify-content: space-between; font-size: 0.78rem; border-top: 1px solid var(--border); padding-top: 12px; font-family: 'JetBrains Mono', monospace; }

        .panel {
            background: var(--surface-0);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 28px;
            margin-bottom: 30px;
        }
        .panel-title { font-size: 1.3rem; font-weight: 800; color: #fff; margin-bottom: 20px; display: flex; align-items: center; justify-content: space-between; }

        .input-row { display: grid; grid-template-columns: 2fr 1fr 1fr auto; gap: 12px; margin-bottom: 20px; }
        input {
            background: var(--bg-1);
            border: 1px solid var(--border);
            color: #fff;
            padding: 10px 14px;
            border-radius: 10px;
            font-size: 0.9rem;
            outline: none;
            transition: border 0.2s;
        }
        input:focus { border-color: var(--accent); }
        .btn {
            background: var(--accent);
            color: #fff;
            border: none;
            padding: 10px 20px;
            border-radius: 10px;
            font-weight: 700;
            font-size: 0.9rem;
            cursor: pointer;
            transition: all 0.2s;
        }
        .btn:hover { background: #4f46e5; }
        .btn-outline { background: transparent; border: 1px solid var(--border); color: var(--text-1); }
        .btn-outline:hover { background: var(--surface-1); border-color: var(--border-hover); }
        .btn-run { background: linear-gradient(135deg, #10b981, #059669); font-size: 1rem; padding: 14px 28px; width: 100%; border-radius: 12px; }
        .btn-run:hover { opacity: 0.9; }

        table { width: 100%; border-collapse: collapse; margin-top: 14px; font-size: 0.9rem; }
        th { text-align: left; padding: 10px 14px; color: var(--text-2); border-bottom: 2px solid var(--border); font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.05em; }
        td { padding: 12px 14px; border-bottom: 1px solid var(--border); }
        tr:hover td { background: var(--surface-1); }

        .results-summary { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin-bottom: 24px; }
        .res-box {
            background: var(--surface-1);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 20px;
            text-align: center;
        }
        .res-box.best { border-color: var(--green); background: linear-gradient(135deg, var(--green-soft), transparent); }
        .res-val { font-size: 2rem; font-weight: 800; font-family: 'JetBrains Mono', monospace; margin: 6px 0; }
        .res-lbl { font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.05em; color: var(--text-2); }

        .heat-table-wrapper { overflow-x: auto; margin-top: 16px; padding-bottom: 12px; }
        .heat-cell {
            min-width: 42px; height: 34px;
            text-align: center;
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.75rem;
            border: 1px solid rgba(255,255,255,0.04);
            border-radius: 4px;
        }
        .heat-opt { outline: 2px solid var(--green); background: rgba(16,185,129,0.3) !important; font-weight: 700; color: #fff; }

        .del-btn { background: none; border: none; color: var(--red); cursor: pointer; font-size: 1.1rem; }
        .alert { background: var(--orange-soft); border: 1px solid rgba(245,158,11,0.3); border-radius: 10px; padding: 14px 18px; margin-bottom: 16px; color: #fbbf24; font-size: 0.9rem; }
    </style>
</head>
<body>

<header>
    <div class="container header-content">
        <div class="logo">
            <span>📦</span> KnapsackIQ
        </div>
        <div class="tag">DAA · Project 5 · Python Engine</div>
    </div>
</header>

<div class="container">
    <div class="hero">
        <span class="tag">Inventory Optimization</span>
        <h1>Intelligent <span class="gradient-text">Warehouse</span> Selection</h1>
        <p>Maximize warehouse profit under finite weight capacity using Greedy Fractional, Dynamic Programming (0/1), and Heuristic evaluation.</p>
    </div>

    <!-- Algorithm Concept Overview -->
    <div class="cards-grid">
        <div class="card">
            <div class="card-icon">⚡</div>
            <div class="card-title">Greedy Fractional</div>
            <div class="card-desc">Sorts by profit/weight ratio. Splits items when needed. Mathematically optimal for continuous products.</div>
            <div class="card-meta"><span>Time: O(n log n)</span><span style="color:var(--green)">Optimal ✓</span></div>
        </div>
        <div class="card" style="border-color: rgba(99,102,241,0.4);">
            <div class="card-icon">🧩</div>
            <div class="card-title">Dynamic Programming</div>
            <div class="card-desc">Constructs 2D subproblem table bottom-up. Guarantees maximum profit for whole indivisible inventory.</div>
            <div class="card-meta"><span>Time: O(nW)</span><span style="color:var(--green)">Optimal ✓</span></div>
        </div>
        <div class="card">
            <div class="card-icon">⚠️</div>
            <div class="card-title">Greedy 0/1 Heuristic</div>
            <div class="card-desc">Greedy ratio selection without splitting. Demonstrates why greedy fails for 0/1 knapsack problems.</div>
            <div class="card-meta"><span>Time: O(n log n)</span><span style="color:var(--red)">Suboptimal ✗</span></div>
        </div>
        <div class="card">
            <div class="card-icon">📊</div>
            <div class="card-title">Scalability Benchmark</div>
            <div class="card-desc">Empirical runtime and profit comparison across scaling input sizes up to thousands of items.</div>
            <div class="card-meta"><span>Metrics: ms & ₹</span><span>Live Benchmark</span></div>
        </div>
    </div>

    <!-- Product Configuration & Inventory Input -->
    <div class="panel">
        <div class="panel-title">
            <span>📋 Warehouse Inventory Input</span>
            <div style="display:flex;gap:10px;">
                <button class="btn btn-outline" onclick="loadSampleData()">📥 Load Sample</button>
                <button class="btn btn-outline" onclick="clearData()">🗑️ Clear</button>
            </div>
        </div>

        <div style="margin-bottom:16px;max-width:300px;">
            <label style="display:block;font-size:0.85rem;margin-bottom:6px;color:var(--text-2);">Warehouse Storage Capacity (kg):</label>
            <input type="number" id="capacity" value="50" min="1" max="100000" style="width:100%;font-size:1.1rem;font-weight:700;">
        </div>

        <div class="input-row">
            <input type="text" id="p-name" placeholder="Product Name (e.g., Laptop)">
            <input type="number" id="p-weight" placeholder="Weight (kg)" min="1">
            <input type="number" id="p-profit" placeholder="Profit (₹)" min="1">
            <button class="btn" onclick="addProduct()">➕ Add Item</button>
        </div>

        <div id="table-container">
            <table>
                <thead>
                    <tr>
                        <th>#</th>
                        <th>Product</th>
                        <th>Weight (kg)</th>
                        <th>Profit (₹)</th>
                        <th>Ratio (₹/kg)</th>
                        <th>Action</th>
                    </tr>
                </thead>
                <tbody id="inventory-tbody"></tbody>
            </table>
        </div>

        <div style="margin-top:24px;">
            <button class="btn btn-run" onclick="runOptimization()">⚡ Run All Optimization Algorithms</button>
        </div>
    </div>

    <!-- Results Panel -->
    <div class="panel" id="results-panel" style="display:none;">
        <div class="panel-title">
            <span>🎯 Optimization Results</span>
        </div>

        <div class="results-summary" id="results-summary"></div>

        <div id="suboptimal-alert" style="display:none;" class="alert"></div>

        <div style="margin-top:20px;">
            <h3 style="color:#fff;margin-bottom:12px;">Detailed Selection Breakdown</h3>
            <table>
                <thead>
                    <tr>
                        <th>Product</th>
                        <th>Weight</th>
                        <th>Profit</th>
                        <th>Ratio</th>
                        <th>Greedy Fractional</th>
                        <th>DP 0/1 (Optimal)</th>
                        <th>Greedy 0/1</th>
                    </tr>
                </thead>
                <tbody id="details-tbody"></tbody>
            </table>
        </div>

        <div style="margin-top:34px;" id="dp-vis-section">
            <h3 style="color:#fff;margin-bottom:6px;">🧩 2D Dynamic Programming Grid</h3>
            <p style="color:var(--text-2);font-size:0.85rem;margin-bottom:12px;">Cells with green borders outline the optimal backtracking path.</p>
            <div class="heat-table-wrapper" id="dp-grid-container"></div>
        </div>
    </div>

    <!-- Scalability Benchmark -->
    <div class="panel">
        <div class="panel-title">
            <span>📈 Scalability & Performance Benchmark</span>
        </div>
        <p style="color:var(--text-2);font-size:0.9rem;margin-bottom:16px;">Test execution time and profit convergence for large scale item sizes.</p>
        
        <div style="display:flex;gap:12px;margin-bottom:20px;">
            <input type="text" id="bench-sizes" value="10, 50, 100, 500, 1000, 2000" style="flex:1;">
            <button class="btn" onclick="runBenchmark()">🚀 Benchmark Scalability</button>
        </div>

        <div id="bench-results" style="display:none;">
            <table>
                <thead>
                    <tr>
                        <th>Input Size (n)</th>
                        <th>Capacity (kg)</th>
                        <th>Greedy Frac (ms)</th>
                        <th>Greedy Frac (₹)</th>
                        <th>DP 0/1 (ms)</th>
                        <th>DP 0/1 (₹)</th>
                        <th>Greedy 0/1 (ms)</th>
                        <th>Greedy 0/1 (₹)</th>
                    </tr>
                </thead>
                <tbody id="bench-tbody"></tbody>
            </table>
        </div>
    </div>
</div>

<script>
let items = [
    { name: "Laptop", weight: 10, profit: 600 },
    { name: "Camera", weight: 20, profit: 1000 },
    { name: "Headphones", weight: 30, profit: 1200 },
    { name: "Smartphone", weight: 5, profit: 450 },
    { name: "Tablet", weight: 15, profit: 750 },
    { name: "Speaker", weight: 8, profit: 350 },
    { name: "Monitor", weight: 25, profit: 900 },
    { name: "Keyboard", weight: 3, profit: 150 }
];

function renderInventory() {
    const tbody = document.getElementById('inventory-tbody');
    tbody.innerHTML = '';
    items.forEach((it, idx) => {
        const ratio = (it.profit / it.weight).toFixed(2);
        tbody.innerHTML += `
            <tr>
                <td style="color:var(--text-2);">${idx + 1}</td>
                <td style="font-weight:600;color:#fff;">${it.name}</td>
                <td>${it.weight} kg</td>
                <td>₹${it.profit.toLocaleString()}</td>
                <td style="font-family:'JetBrains Mono';color:var(--accent);">${ratio}</td>
                <td><button class="del-btn" onclick="removeItem(${idx})">×</button></td>
            </tr>
        `;
    });
}

function addProduct() {
    const name = document.getElementById('p-name').value.trim() || `Item ${items.length + 1}`;
    const weight = parseFloat(document.getElementById('p-weight').value);
    const profit = parseFloat(document.getElementById('p-profit').value);
    if (!weight || !profit || weight <= 0 || profit <= 0) return alert('Enter valid weight and profit.');
    items.push({ name, weight, profit });
    document.getElementById('p-name').value = '';
    document.getElementById('p-weight').value = '';
    document.getElementById('p-profit').value = '';
    renderInventory();
}

function removeItem(idx) {
    items.splice(idx, 1);
    renderInventory();
}

function loadSampleData() {
    items = [
        { name: "Laptop", weight: 10, profit: 600 },
        { name: "Camera", weight: 20, profit: 1000 },
        { name: "Headphones", weight: 30, profit: 1200 },
        { name: "Smartphone", weight: 5, profit: 450 },
        { name: "Tablet", weight: 15, profit: 750 },
        { name: "Speaker", weight: 8, profit: 350 },
        { name: "Monitor", weight: 25, profit: 900 },
        { name: "Keyboard", weight: 3, profit: 150 }
    ];
    document.getElementById('capacity').value = 50;
    renderInventory();
}

function clearData() {
    items = [];
    renderInventory();
    document.getElementById('results-panel').style.display = 'none';
}

async function runOptimization() {
    if (!items.length) return alert('Please add products first.');
    const capacity = parseFloat(document.getElementById('capacity').value) || 50;

    const res = await fetch('/api/optimize', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ items, capacity })
    });
    const data = await res.json();
    displayResults(data);
}

function displayResults(data) {
    const { gf, dp, g01 } = data;
    document.getElementById('results-panel').style.display = 'block';

    const maxProfit = Math.max(gf.total_profit, dp.total_profit, g01.total_profit);

    document.getElementById('results-summary').innerHTML = `
        <div class="res-box ${gf.total_profit === maxProfit ? 'best' : ''}">
            <div class="res-lbl">Greedy Fractional</div>
            <div class="res-val" style="color:var(--green)">₹${gf.total_profit.toLocaleString()}</div>
            <div style="font-size:0.8rem;color:var(--text-2);">${gf.total_weight} kg · ${gf.time_ms} ms</div>
        </div>
        <div class="res-box ${dp.total_profit === maxProfit ? 'best' : ''}">
            <div class="res-lbl">DP 0/1 Knapsack (Optimal)</div>
            <div class="res-val" style="color:var(--blue)">₹${dp.total_profit.toLocaleString()}</div>
            <div style="font-size:0.8rem;color:var(--text-2);">${dp.total_weight} kg · ${dp.time_ms} ms</div>
        </div>
        <div class="res-box ${g01.total_profit === maxProfit ? 'best' : ''}">
            <div class="res-lbl">Greedy 0/1 Heuristic</div>
            <div class="res-val" style="color:var(--orange)">₹${g01.total_profit.toLocaleString()}</div>
            <div style="font-size:0.8rem;color:var(--text-2);">${g01.total_weight} kg · ${g01.time_ms} ms</div>
        </div>
    `;

    // Alert if Greedy 0/1 failed
    const alertBox = document.getElementById('suboptimal-alert');
    if (g01.total_profit < dp.total_profit) {
        const diff = dp.total_profit - g01.total_profit;
        alertBox.style.display = 'block';
        alertBox.innerHTML = `⚠️ <strong>Suboptimal Greedy Performance:</strong> Greedy 0/1 missed optimal combination by ₹${diff.toLocaleString()} (${((diff/dp.total_profit)*100).toFixed(1)}% loss) because it left unused warehouse capacity.`;
    } else {
        alertBox.style.display = 'none';
    }

    // Detail breakdown
    const dtbody = document.getElementById('details-tbody');
    dtbody.innerHTML = '';
    items.forEach((it, i) => {
        const gfSel = gf.selections.find(s => s.name === it.name);
        const gfTxt = gfSel && gfSel.taken ? (gfSel.fraction === 1 ? '✅ 100%' : `🔶 ${(gfSel.fraction*100).toFixed(0)}%`) : '❌ 0%';
        const dpTxt = dp.selected[i] ? '✅ 100%' : '❌ 0%';
        const g01Txt = g01.selected[i] ? '✅ 100%' : '❌ 0%';

        dtbody.innerHTML += `
            <tr>
                <td style="color:#fff;font-weight:600;">${it.name}</td>
                <td>${it.weight} kg</td>
                <td>₹${it.profit.toLocaleString()}</td>
                <td>${(it.profit/it.weight).toFixed(2)}</td>
                <td style="color:var(--green)">${gfTxt}</td>
                <td style="color:var(--blue)">${dpTxt}</td>
                <td style="color:var(--orange)">${g01Txt}</td>
            </tr>
        `;
    });

    // DP Grid
    if (dp.dp_table && items.length <= 15 && dp.capacity <= 60) {
        document.getElementById('dp-vis-section').style.display = 'block';
        let gridHtml = '<table><thead><tr><th>Item \\ Cap</th>';
        for (let w = 0; w <= dp.capacity; w++) gridHtml += `<th>${w}</th>`;
        gridHtml += '</tr></thead><tbody>';

        const optSet = new Set(dp.optimal_path.map(p => `${p[0]},${p[1]}`));

        for (let i = 0; i <= items.length; i++) {
            const name = i === 0 ? '0 (none)' : `${i}. ${items[i-1].name.substring(0,6)}`;
            gridHtml += `<tr><td style="font-weight:600;white-space:nowrap;position:sticky;left:0;background:var(--surface-0);">${name}</td>`;
            for (let w = 0; w <= dp.capacity; w++) {
                const isOpt = optSet.has(`${i},${w}`);
                const val = dp.dp_table[i][w];
                const intensity = Math.min(1, val / (dp.total_profit || 1));
                const bg = `rgba(99,102,241,${(intensity * 0.4).toFixed(2)})`;
                gridHtml += `<td class="heat-cell ${isOpt ? 'heat-opt' : ''}" style="background:${bg};">${val}</td>`;
            }
            gridHtml += '</tr>';
        }
        gridHtml += '</tbody></table>';
        document.getElementById('dp-grid-container').innerHTML = gridHtml;
    } else {
        document.getElementById('dp-vis-section').style.display = 'none';
    }
}

async function runBenchmark() {
    const raw = document.getElementById('bench-sizes').value;
    const sizes = raw.split(',').map(s => parseInt(s.trim())).filter(n => !isNaN(n));
    if (!sizes.length) return alert('Enter valid comma separated sizes.');

    const res = await fetch('/api/benchmark', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ sizes })
    });
    const data = await res.json();
    document.getElementById('bench-results').style.display = 'block';
    const btbody = document.getElementById('bench-tbody');
    btbody.innerHTML = '';

    data.forEach(row => {
        btbody.innerHTML += `
            <tr>
                <td style="font-weight:700;color:#fff;">${row.n}</td>
                <td>${row.capacity.toLocaleString()}</td>
                <td style="color:var(--green)">${row.gf_time}</td>
                <td style="color:var(--green)">₹${row.gf_profit.toLocaleString()}</td>
                <td style="color:var(--blue)">${row.dp_time !== null ? row.dp_time : 'Skipped'}</td>
                <td style="color:var(--blue)">${row.dp_profit !== null ? '₹' + row.dp_profit.toLocaleString() : 'Skipped'}</td>
                <td style="color:var(--orange)">${row.g01_time}</td>
                <td style="color:var(--orange)">₹${row.g01_profit.toLocaleString()}</td>
            </tr>
        `;
    });
}

renderInventory();
</script>
</body>
</html>
"""

def greedy_fractional(items, capacity):
    t0 = time.perf_counter()
    sorted_items = sorted(
        [dict(**item, ratio=item["profit"] / item["weight"], idx=i) for i, item in enumerate(items)],
        key=lambda x: x["ratio"],
        reverse=True
    )
    rem = capacity
    tot_profit = 0.0
    tot_weight = 0.0
    selections = []

    for item in sorted_items:
        if rem <= 0:
            selections.append({**item, "fraction": 0.0, "taken": False})
            continue
        if item["weight"] <= rem:
            rem -= item["weight"]
            tot_profit += item["profit"]
            tot_weight += item["weight"]
            selections.append({**item, "fraction": 1.0, "taken": True})
        else:
            frac = rem / item["weight"]
            tot_profit += item["profit"] * frac
            tot_weight += rem
            selections.append({**item, "fraction": round(frac, 4), "taken": True})
            rem = 0

    elapsed = (time.perf_counter() - t0) * 1000
    return {
        "total_profit": round(tot_profit, 2),
        "total_weight": round(tot_weight, 2),
        "selections": selections,
        "time_ms": round(elapsed, 3)
    }

def dp_01_knapsack(items, capacity):
    t0 = time.perf_counter()
    n = len(items)
    W = int(capacity)
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        wi = int(items[i - 1]["weight"])
        pi = int(items[i - 1]["profit"])
        for w in range(W + 1):
            if wi <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - wi] + pi)
            else:
                dp[i][w] = dp[i - 1][w]

    selected = [False] * n
    opt_path = []
    w = W
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected[i - 1] = True
            opt_path.append((i, w))
            w -= int(items[i - 1]["weight"])

    tot_profit = dp[n][W]
    tot_weight = sum(items[i]["weight"] for i in range(n) if selected[i])
    elapsed = (time.perf_counter() - t0) * 1000

    return {
        "total_profit": tot_profit,
        "total_weight": tot_weight,
        "selected": selected,
        "capacity": W,
        "dp_table": dp if (n <= 15 and W <= 60) else None,
        "optimal_path": opt_path,
        "time_ms": round(elapsed, 3)
    }

def greedy_01_knapsack(items, capacity):
    t0 = time.perf_counter()
    sorted_items = sorted(
        [dict(**item, ratio=item["profit"] / item["weight"], idx=i) for i, item in enumerate(items)],
        key=lambda x: x["ratio"],
        reverse=True
    )
    rem = capacity
    tot_profit = 0
    tot_weight = 0
    selected_indices = set()

    for item in sorted_items:
        if item["weight"] <= rem:
            rem -= item["weight"]
            tot_profit += item["profit"]
            tot_weight += item["weight"]
            selected_indices.add(item["idx"])

    selected = [i in selected_indices for i in range(len(items))]
    elapsed = (time.perf_counter() - t0) * 1000
    return {
        "total_profit": tot_profit,
        "total_weight": tot_weight,
        "selected": selected,
        "time_ms": round(elapsed, 3)
    }

class KnapsackHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML_PAGE.encode("utf-8"))

    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)
        req = json.loads(post_data.decode('utf-8'))

        if self.path == '/api/optimize':
            items = req["items"]
            capacity = float(req["capacity"])
            gf = greedy_fractional(items, capacity)
            dp = dp_01_knapsack(items, capacity)
            g01 = greedy_01_knapsack(items, capacity)

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"gf": gf, "dp": dp, "g01": g01}).encode('utf-8'))

        elif self.path == '/api/benchmark':
            sizes = req.get("sizes", [10, 50, 100, 500])
            results = []
            for n in sizes:
                mock_items = [
                    {"name": f"I{i+1}", "weight": random.randint(1, 100), "profit": random.randint(1, 500)}
                    for i in range(n)
                ]
                cap = int(50 * n / 2)
                gf = greedy_fractional(mock_items, cap)
                g01 = greedy_01_knapsack(mock_items, cap)
                dp_res = None
                if n * cap < 15_000_000:
                    dp_res = dp_01_knapsack(mock_items, cap)

                results.append({
                    "n": n,
                    "capacity": cap,
                    "gf_time": gf["time_ms"],
                    "gf_profit": gf["total_profit"],
                    "dp_time": dp_res["time_ms"] if dp_res else None,
                    "dp_profit": dp_res["total_profit"] if dp_res else None,
                    "g01_time": g01["time_ms"],
                    "g01_profit": g01["total_profit"]
                })

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(results).encode('utf-8'))

def run_server():
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), KnapsackHandler) as httpd:
        print(f"\\n" + "="*60)
        print(f" KnapsackIQ Pure-Python Optimization Server Running!")
        print(f" URL: http://localhost:{PORT}")
        print(f"="*60 + "\\n")
        try:
            webbrowser.open(f"http://localhost:{PORT}")
        except:
            pass
        httpd.serve_forever()

if __name__ == "__main__":
    run_server()
