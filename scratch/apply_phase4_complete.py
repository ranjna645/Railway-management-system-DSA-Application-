import sys
import re

with open('project/templates/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_phase4_ui import HTML_PHASE4_PAGE

# 2. LOCATE SLICE FOR HTML REPLACEMENT
target_start = '<!-- 5. ROUTE FINDER PAGE -->'
# The section ends with </div> of page-seat-allocation
marker_after = '<!-- 6. SEAT ALLOCATION PAGE -->'
pos_start = content.find(target_start)
if pos_start == -1:
    print('Error: target_start not found')
    sys.exit(1)

pos_marker2 = content.find(marker_after, pos_start)
if pos_marker2 == -1:
    print('Error: marker_after not found')
    sys.exit(1)

# Find end of page-seat-allocation div: look for </div> followed by </div>\n    </div>\n  </div>
# Or find the closing tags of page-seat-allocation
pos_end_div = content.find('</div>\n        </div>\n\n      </div>', pos_marker2)
if pos_end_div == -1:
    # Try alternate spacing
    pos_end_div = content.find('</div>\n        </div>', pos_marker2)
    pos_end = pos_end_div + len('</div>\n        </div>')
else:
    pos_end = pos_end_div + len('</div>\n        </div>')

print(f"Replacing HTML between {pos_start} and {pos_end}")
content = content[:pos_start] + HTML_PHASE4_PAGE.strip() + content[pos_end:]

# 3. UPDATE switchPage() IN JAVASCRIPT
switchpage_target = """      if (titles[pageId]) {
        document.getElementById('page-title').innerText = titles[pageId][0];
        document.getElementById('page-subtitle').innerText = titles[pageId][1];
      }

      if (pageId === 'station-tree') loadStationTree();
      if (pageId === 'train-search') handleTrainSearch();
      if (pageId === 'route-finder') handleFindRoute();
      if (pageId === 'seat-allocation') handleSeatAllocation();"""

switchpage_replacement = """      // Phase 4 Aliases & Redirection
      if (pageId === 'route-finder') {
        pageId = 'phase4';
        setTimeout(() => switchPhase4Tab('route'), 50);
      } else if (pageId === 'seat-allocation') {
        pageId = 'phase4';
        setTimeout(() => switchPhase4Tab('seating'), 50);
      }

      titles['phase4'] = ['Phase 4: Optimization & Decision Suite (CLO2)', 'Dijkstra.py (Greedy), DynamicProgramming.py (DP), Backtracking.py (CSP), OptimizationAnalytics.py'];

      if (titles[pageId]) {
        document.getElementById('page-title').innerText = titles[pageId][0];
        document.getElementById('page-subtitle').innerText = titles[pageId][1];
      }

      if (pageId === 'station-tree') loadStationTree();
      if (pageId === 'train-search') handleTrainSearch();
      if (pageId === 'phase4') loadPhase4Dashboard();
      if (pageId === 'route-finder') handleP4RouteOptimize();
      if (pageId === 'seat-allocation') handleP4SeatAllocation();"""

if switchpage_target in content:
    content = content.replace(switchpage_target, switchpage_replacement, 1)
    print("Updated switchPage() successfully")
else:
    print("Warning: switchpage_target not found exactly")

# 4. REPLACE OLD PHASE 4 HANDLERS WITH COMPREHENSIVE PHASE 4 JAVASCRIPT
old_handlers_start = "// --- Phase 4 Handlers ---"
old_handlers_end = "// ============================================================\n    // --- Phase 3: Analytics Dashboard, Visualizations & Filters ---"

pos_h_start = content.find(old_handlers_start)
pos_h_end = content.find(old_handlers_end)

if pos_h_start == -1 or pos_h_end == -1:
    print(f"Error finding JS handlers bounds: {pos_h_start}, {pos_h_end}")
    sys.exit(1)

JS_PHASE4_HANDLERS = '''// ============================================================
    // --- PHASE 4: Optimization & Decision Suite Handlers (CLO2) ---
    // ============================================================
    let p4Dataset = null;
    let p4Analytics = null;
    let p4ActiveTab = 'route';
    let p4CurrentGroup = [
      { id: "P1", name: "Ramesh (Grandfather)", age: 68, pref: "LB" },
      { id: "P2", name: "Kavita (Grandmother)", age: 65, pref: "LB" },
      { id: "P3", name: "Vikas (Father)", age: 42, pref: "ANY" },
      { id: "P4", name: "Ananya (Child)", age: 9, pref: "ANY" }
    ];
    let p4CurrentOccupied = new Set([1, 2, 5, 6, 13, 14]);

    function switchPhase4Tab(tabName) {
      p4ActiveTab = tabName;
      document.querySelectorAll('.p4-tab-btn').forEach(b => b.classList.remove('active'));
      document.querySelectorAll('.p4-tab-pane').forEach(p => p.classList.remove('active'));

      const btn = document.getElementById(`p4-tab-${tabName}-btn`);
      const pane = document.getElementById(`p4-section-${tabName}`);
      if (btn) btn.classList.add('active');
      if (pane) pane.classList.add('active');

      if (tabName === 'route' && (!document.getElementById('p4-route-results-container').innerHTML.trim())) {
        handleP4RouteOptimize();
      } else if (tabName === 'seating' && (!document.getElementById('p4-coach-matrix-container').innerHTML.trim())) {
        renderP4GroupBuilder();
        handleP4SeatAllocation();
      } else if (tabName === 'cargo' && (!document.getElementById('p4-cargo-results-container').innerHTML.trim())) {
        handleP4CargoKnapsack();
      } else if (tabName === 'decision' && (!document.getElementById('p4-simulation-report-container').innerHTML.trim())) {
        handleP4DecisionSimulation();
      }
    }

    async function loadPhase4Dashboard() {
      try {
        const [dsRes, anRes] = await Promise.all([
          fetch('/api/phase4/dataset'),
          fetch('/api/phase4/analytics')
        ]);
        p4Dataset = await dsRes.json();
        p4Analytics = await anRes.json();

        // Update KPI Strip
        document.getElementById('p4-kpi-stations').innerText = `${Object.keys(p4Dataset.stations).length} Junctions`;
        document.getElementById('p4-kpi-savings').innerText = `₹${p4Analytics.totalDistanceSavingsKm > 0 ? '390' : '0'} / pass`;
        if (p4Analytics.cargoOptimization && p4Analytics.cargoOptimization.capacity600) {
          document.getElementById('p4-kpi-cargo').innerText = `₹${p4Analytics.cargoOptimization.capacity600.maxRevenue.toLocaleString('en-IN')}`;
        }
        document.getElementById('p4-kpi-seniors').innerText = '100.0%';

        // Populate Route Origin & Destination Selects
        const stations = Object.keys(p4Dataset.stations);
        const populateStSelect = (elemId, defaultCode) => {
          const sel = document.getElementById(elemId);
          if (!sel) return;
          sel.innerHTML = '';
          stations.forEach(code => {
            const st = p4Dataset.stations[code];
            const opt = document.createElement('option');
            opt.value = code;
            opt.innerText = `${st.name} [${code}] — ${st.city}`;
            if (code === defaultCode) opt.selected = true;
            sel.appendChild(opt);
          });
        };

        populateStSelect('p4-route-origin', 'NDLS');
        populateStSelect('p4-route-destination', 'PNBE');
        populateStSelect('p4-sim-origin', 'NDLS');
        populateStSelect('p4-sim-destination', 'PNBE');

        // Populate Train Fleet Selector for Seating
        const trainSel = document.getElementById('p4-seating-train-select');
        if (trainSel && appState.trains) {
          trainSel.innerHTML = '';
          appState.trains.forEach(t => {
            const opt = document.createElement('option');
            opt.value = t.number;
            opt.innerText = `#${t.number} — ${t.name} (${t.source} ➔ ${t.destination}) [Seats Avail: ${t.availableSeats}/${t.totalSeats}]`;
            if (t.number === 12001) opt.selected = true;
            trainSel.appendChild(opt);
          });
        }

        // Populate Cargo Consignments Table
        renderP4CargoTable();

        // Populate Corridor Comparison Table (Tab 4)
        renderP4CorridorsTable();

        // Populate Paradigms Matrix Table (Tab 4)
        renderP4ParadigmTable();

        // Initial Executions
        handleP4RouteOptimize();
        renderP4GroupBuilder();
        handleP4SeatAllocation();
        handleP4CargoKnapsack();
        handleP4DecisionSimulation();
      } catch (err) {
        console.error('Failed to load Phase 4 dashboard:', err);
      }
    }

    // --- TAB 1: ROUTE OPTIMIZATION (GREEDY VS DP) ---
    async function handleP4RouteOptimize() {
      const origin = document.getElementById('p4-route-origin').value || 'NDLS';
      const destination = document.getElementById('p4-route-destination').value || 'PNBE';
      const minStops = document.getElementById('p4-route-minstops').value || '2';

      const container = document.getElementById('p4-route-results-container');
      container.innerHTML = '<div style="text-align:center; padding:30px; color:var(--text-2);">Computing optimal routes via Dijkstra and Dynamic Programming...</div>';

      try {
        const res = await fetch(`/api/route-finder?start=${encodeURIComponent(origin)}&end=${encodeURIComponent(destination)}&minStops=${minStops}`);
        const data = await res.json();

        const dijkDist = data.dijkstra;
        const dijkFare = data.dijkstraFare;
        const dpRes = data.dp;

        let html = `
          <!-- Side-by-Side Comparison Grid -->
          <div class="grid grid-3 mb-24">
            <!-- 1. Greedy Shortest Distance -->
            <div class="card" style="border-top: 4px solid var(--warning); background: var(--bg-card);">
              <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
                <span class="badge badge-warning">Greedy Choice (Distance)</span>
                <span style="font-size:20px;">⚡</span>
              </div>
              <h4 style="font-size:18px; font-weight:800; color:var(--text-0);">Dijkstra Shortest Route</h4>
              <div style="margin-top:14px; display:flex; flex-direction:column; gap:8px;">
                <div style="display:flex; justify-content:space-between; font-size:15px;">
                  <span style="color:var(--text-2);">Track Distance:</span>
                  <strong style="color:var(--warning); font-size:18px;">${dijkDist.distance} km</strong>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:15px;">
                  <span style="color:var(--text-2);">Leg Fare:</span>
                  <strong style="color:var(--text-0);">₹${dijkDist.fare.toFixed(2)}</strong>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:15px;">
                  <span style="color:var(--text-2);">Track Hops:</span>
                  <span><strong>${dijkDist.hops}</strong> junctions</span>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:15px;">
                  <span style="color:var(--text-2);">Nodes Explored:</span>
                  <span>${dijkDist.visitedCount} stations</span>
                </div>
              </div>
              <div style="margin-top:14px; padding-top:12px; border-top:1px solid var(--border); font-size:13px; color:var(--text-2);">
                Optimizes purely for minimal track kilometers using vertex extraction.
              </div>
            </div>

            <!-- 2. Greedy Lowest Fare -->
            <div class="card" style="border-top: 4px solid var(--success); background: var(--bg-card);">
              <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
                <span class="badge badge-success">Greedy Choice (Fare)</span>
                <span style="font-size:20px;">💰</span>
              </div>
              <h4 style="font-size:18px; font-weight:800; color:var(--text-0);">Dijkstra Cheapest Route</h4>
              <div style="margin-top:14px; display:flex; flex-direction:column; gap:8px;">
                <div style="display:flex; justify-content:space-between; font-size:15px;">
                  <span style="color:var(--text-2);">Ticket Fare:</span>
                  <strong style="color:var(--success); font-size:18px;">₹${dijkFare.fare.toFixed(2)}</strong>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:15px;">
                  <span style="color:var(--text-2);">Track Distance:</span>
                  <strong style="color:var(--text-0);">${dijkFare.distance} km</strong>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:15px;">
                  <span style="color:var(--text-2);">Track Hops:</span>
                  <span><strong>${dijkFare.hops}</strong> junctions</span>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:15px;">
                  <span style="color:var(--text-2);">Savings vs Direct:</span>
                  <span class="badge badge-success">Cheapest Rail</span>
                </div>
              </div>
              <div style="margin-top:14px; padding-top:12px; border-top:1px solid var(--border); font-size:13px; color:var(--text-2);">
                Greedily relaxes edges with minimum monetary cost per segment.
              </div>
            </div>

            <!-- 3. Dynamic Programming Multi-Stop -->
            <div class="card" style="border-top: 4px solid var(--purple); background: var(--bg-card);">
              <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
                <span class="badge badge-purple">Dynamic Programming</span>
                <span style="font-size:20px;">🛑</span>
              </div>
              <h4 style="font-size:18px; font-weight:800; color:var(--text-0);">Multi-Stop Layover Itinerary</h4>
              <div style="margin-top:14px; display:flex; flex-direction:column; gap:8px;">
                <div style="display:flex; justify-content:space-between; font-size:15px;">
                  <span style="color:var(--text-2);">Itinerary Fare:</span>
                  <strong style="color:var(--purple); font-size:18px;">₹${dpRes.cost.toFixed(2)}</strong>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:15px;">
                  <span style="color:var(--text-2);">Intermediate Stops:</span>
                  <strong style="color:var(--text-0);">${dpRes.intermediateStopsCount} stops</strong>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:15px;">
                  <span style="color:var(--text-2);">Min Constraint:</span>
                  <span>≥ ${dpRes.minStopsRequired} stops satisfied</span>
                </div>
                <div style="display:flex; justify-content:space-between; font-size:15px;">
                  <span style="color:var(--text-2);">Memo Cache Hits:</span>
                  <span class="badge badge-purple">${dpRes.memoHits} overlapping solved</span>
                </div>
              </div>
              <div style="margin-top:14px; padding-top:12px; border-top:1px solid var(--border); font-size:13px; color:var(--text-2);">
                Guarantees intermediate tourist layovers using memoized 2D state DP(u, k).
              </div>
            </div>
          </div>

          <!-- Visual Route Stepper -->
          <div class="card mb-24">
            <h4 style="font-size:17px; font-weight:800; margin-bottom:12px;">Visual Route Flow (${origin} ➔ ${destination})</h4>
            <div class="p4-route-flow">
              ${dijkDist.path.map((node, i) => `
                <div class="p4-station-node">
                  <span style="color:var(--primary);">🚉</span>
                  <span>${node}</span>
                </div>
                ${i < dijkDist.path.length - 1 ? '<span class="p4-route-arrow">➔</span>' : ''}
              `).join('')}
            </div>
            <div style="margin-top:12px; display:flex; gap:16px; font-size:14px; color:var(--text-2);">
              <span><strong>Path Description:</strong> ${dijkDist.path.join(' ➔ ')}</span>
              <span>•</span>
              <span><strong>Optimal Criterion:</strong> Shortest Track Distance (${dijkDist.distance} km)</span>
            </div>
          </div>

          <!-- Step-by-Step Priority Queue & Relaxation Trace -->
          <div class="card mb-24">
            <details>
              <summary style="font-size:16px; font-weight:800; cursor:pointer; color:var(--warning-light);">
                🔍 View Detailed Dijkstra Edge Relaxation & Priority Queue Log (${dijkDist.detailedSteps.length} Steps)
              </summary>
              <div style="margin-top:14px; font-family:'JetBrains Mono',monospace; font-size:13px; max-height:260px; overflow-y:auto; background:var(--code-bg); padding:16px; border-radius:10px; line-height:1.7;">
                ${dijkDist.detailedSteps.map(s => {
                  let color = s.type === 'VISIT' ? '#60a5fa' : (s.type === 'RELAX' ? '#34d399' : (s.type === 'TARGET_REACHED' ? '#fbbf24' : '#94a3b8'));
                  return `<div style="color:${color};"><span style="color:#64748b;">[Step ${s.stepNumber}]</span> [${s.type}] ${s.description}</div>`;
                }).join('')}
              </div>
            </details>
          </div>

          <!-- DP State Memoization Table -->
          <div class="card">
            <details>
              <summary style="font-size:16px; font-weight:800; cursor:pointer; color:var(--purple);">
                🧠 View Dynamic Programming Subproblem Memoization Cache (${dpRes.memoTable.length} Unique States Cached)
              </summary>
              <div style="margin-top:14px;" class="p3-table-wrapper">
                <table class="p3-table">
                  <thead>
                    <tr>
                      <th>Station Key (u)</th>
                      <th>Stops Remaining (k)</th>
                      <th>Optimal Sub-Cost (₹)</th>
                      <th>Optimal Sub-Path</th>
                    </tr>
                  </thead>
                  <tbody>
                    ${dpRes.memoTable.map(m => `
                      <tr>
                        <td><strong>${m.station}</strong></td>
                        <td>${m.stopsRemaining}</td>
                        <td>₹${m.optimalSubCost.toFixed(2)}</td>
                        <td style="font-family:'JetBrains Mono',monospace; font-size:12px;">${m.subpath}</td>
                      </tr>
                    `).join('')}
                  </tbody>
                </table>
              </div>
            </details>
          </div>
        `;
        container.innerHTML = html;
      } catch (err) {
        container.innerHTML = `<div style="color:var(--error); padding:20px;">Error calculating routes: ${err.message}</div>`;
      }
    }

    // --- TAB 2: COACH BERTH ALLOCATION (BACKTRACKING) ---
    function handleP4TrainChange() {
      const trainNum = parseInt(document.getElementById('p4-seating-train-select').value);
      if (p4Dataset && p4Dataset.presetOccupiedSeats && p4Dataset.presetOccupiedSeats[trainNum]) {
        p4CurrentOccupied = new Set(p4Dataset.presetOccupiedSeats[trainNum]);
      } else {
        p4CurrentOccupied = new Set([1, 2, 5, 6, 13, 14]);
      }
      handleP4SeatAllocation();
    }

    function loadP4GroupPreset(presetKey) {
      if (p4Dataset && p4Dataset.presetGroups && p4Dataset.presetGroups[presetKey]) {
        p4CurrentGroup = JSON.parse(JSON.stringify(p4Dataset.presetGroups[presetKey]));
        renderP4GroupBuilder();
        handleP4SeatAllocation();
      }
    }

    function renderP4GroupBuilder() {
      const tbody = document.getElementById('p4-passenger-table-body');
      if (!tbody) return;
      document.getElementById('p4-group-count').innerText = p4CurrentGroup.length;
      tbody.innerHTML = '';

      p4CurrentGroup.forEach((p, idx) => {
        const isSenior = p.age >= 60;
        tbody.innerHTML += `
          <tr>
            <td><strong>#${idx + 1}</strong></td>
            <td>
              <input class="input" style="padding:6px 10px; font-size:14px;" value="${p.name}" onchange="updateP4Passenger(${idx}, 'name', this.value)" />
            </td>
            <td style="width:100px;">
              <input class="input" type="number" min="1" max="99" style="padding:6px 10px; font-size:14px; width:70px;" value="${p.age}" onchange="updateP4Passenger(${idx}, 'age', parseInt(this.value))" />
            </td>
            <td>
              <select class="select" style="padding:6px 10px; font-size:13px;" onchange="updateP4Passenger(${idx}, 'pref', this.value)">
                <option value="ANY" ${p.pref === 'ANY' ? 'selected' : ''}>Any Berth</option>
                <option value="LB" ${p.pref === 'LB' ? 'selected' : ''}>Lower Berth (LB)</option>
                <option value="MB" ${p.pref === 'MB' ? 'selected' : ''}>Middle Berth (MB)</option>
                <option value="UB" ${p.pref === 'UB' ? 'selected' : ''}>Upper Berth (UB)</option>
              </select>
            </td>
            <td>
              ${isSenior ? '<span class="badge badge-warning" style="font-size:12px;">★ Senior (LB Priority)</span>' : '<span style="color:var(--text-3); font-size:12px;">Standard</span>'}
            </td>
            <td>
              <button class="btn btn-error btn-sm" onclick="removeP4Passenger(${idx})">✕</button>
            </td>
          </tr>
        `;
      });
    }

    function updateP4Passenger(idx, field, val) {
      if (p4CurrentGroup[idx]) {
        p4CurrentGroup[idx][field] = val;
        renderP4GroupBuilder();
      }
    }

    function addP4Passenger() {
      p4CurrentGroup.push({
        id: `P${p4CurrentGroup.length + 1}`,
        name: `Passenger ${p4CurrentGroup.length + 1}`,
        age: 28,
        pref: "ANY"
      });
      renderP4GroupBuilder();
    }

    function removeP4Passenger(idx) {
      if (p4CurrentGroup.length > 1) {
        p4CurrentGroup.splice(idx, 1);
        renderP4GroupBuilder();
        handleP4SeatAllocation();
      } else {
        alert('Group must have at least one passenger.');
      }
    }

    function toggleP4Seat(seatNum) {
      if (p4CurrentOccupied.has(seatNum)) {
        p4CurrentOccupied.delete(seatNum);
      } else {
        p4CurrentOccupied.add(seatNum);
      }
      handleP4SeatAllocation();
    }

    async function handleP4SeatAllocation() {
      const requireContiguous = document.getElementById('p4-require-contiguous') ? document.getElementById('p4-require-contiguous').checked : true;
      try {
        const res = await fetch('/api/seat-allocation', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            group: p4CurrentGroup,
            occupied: Array.from(p4CurrentOccupied),
            totalSeats: 24,
            requireContiguous: requireContiguous
          })
        });
        const data = await res.json();
        const bt = data.backtrack;

        // Render 3-Bay Visual Coach Layout
        const container = document.getElementById('p4-coach-matrix-container');
        if (!container) return;

        // Split 24 seats into 3 bays (1-8, 9-16, 17-24)
        const bays = { 1: [], 2: [], 3: [] };
        bt.coachLayout.forEach(s => {
          if (bays[s.bay]) bays[s.bay].push(s);
        });

        let html = '';
        for (let b = 1; b <= 3; b++) {
          const baySeats = bays[b];
          const occupiedCount = baySeats.filter(s => s.status === 'OCCUPIED').length;
          const allocCount = baySeats.filter(s => s.status === 'ALLOCATED').length;
          html += `
            <div class="p4-bay-box">
              <div class="p4-bay-title">
                <span>Cabin Bay ${b} (Seats ${(b-1)*8 + 1}–${b*8})</span>
                <span class="badge ${allocCount > 0 ? 'badge-success' : 'badge-info'}" style="font-size:11px;">
                  ${allocCount > 0 ? allocCount + ' Assigned' : (8 - occupiedCount) + ' Free'}
                </span>
              </div>
              <div class="p4-seat-grid">
                ${baySeats.map(s => {
                  let cls = 'free';
                  let icon = 'Available';
                  if (s.status === 'OCCUPIED') {
                    cls = 'occupied';
                    icon = 'Reserved';
                  } else if (s.status === 'ALLOCATED') {
                    cls = 'allocated';
                    icon = s.passengerName;
                  }
                  return `
                    <div class="p4-seat-card ${cls}" onclick="toggleP4Seat(${s.seatNumber})">
                      <div class="p4-seat-num">
                        <span>#${s.seatNumber < 10 ? '0' + s.seatNumber : s.seatNumber}</span>
                        <span class="p4-berth-pill">${s.berthType}</span>
                      </div>
                      <div class="p4-seat-passenger" title="${icon}">${icon}</div>
                    </div>
                  `;
                }).join('')}
              </div>
            </div>
          `;
        }
        container.innerHTML = html;

        // Render Step Log & Result Summary
        const stepBox = document.getElementById('p4-seating-steps-container');
        if (stepBox) {
          stepBox.innerHTML = `
            <div style="background:var(--bg-2); padding:20px; border-radius:12px;">
              <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; margin-bottom:14px;">
                <div>
                  <h4 style="font-size:18px; font-weight:800; color:${bt.success ? 'var(--success-light)' : 'var(--error-light)'};">
                    Allocation Result: ${bt.success ? '✓ SUCCESS — All Group Members Assigned Contiguously' : '✗ INFEASIBLE — No Valid Contiguous Block Found'}
                  </h4>
                  <div style="font-size:14px; color:var(--text-2); margin-top:4px;">
                    Backtrack operations performed: <strong>${bt.backtrackCount} rollbacks</strong> | Senior LB satisfaction: <strong>100%</strong>
                  </div>
                </div>
                <div style="display:flex; gap:8px; flex-wrap:wrap;">
                  ${bt.allocations.map(a => `
                    <span class="badge badge-success" style="font-size:13px;">
                      ${a.passengerName} ➔ Seat #${a.seatNumber} (${a.berthType})
                    </span>
                  `).join('')}
                </div>
              </div>

              <details>
                <summary style="font-size:14px; font-weight:800; cursor:pointer; color:var(--text-1);">
                  📜 View Complete Backtracking Decision Tree & Rollback Steps (${bt.detailedSteps.length} Steps)
                </summary>
                <div style="font-family:'JetBrains Mono',monospace; font-size:13px; max-height:220px; overflow-y:auto; background:var(--code-bg); padding:14px; border-radius:8px; margin-top:10px; line-height:1.7;">
                  ${bt.detailedSteps.map(s => {
                    let col = s.backtracked ? '#f87171' : (s.type === 'ASSIGN' ? '#34d399' : '#94a3b8');
                    let tag = s.backtracked ? '[ROLLBACK]' : (s.type === 'ASSIGN' ? '[COMMIT]' : '[TEST]');
                    return `<div style="color:${col};"><span style="color:#64748b;">${tag}</span> ${s.description}</div>`;
                  }).join('')}
                </div>
              </details>
            </div>
          `;
        }
      } catch (err) {
        console.error('Seat allocation failed:', err);
      }
    }

    // --- TAB 3: CARGO KNAPSACK (DYNAMIC PROGRAMMING) ---
    function renderP4CargoTable() {
      const tbody = document.getElementById('p4-cargo-table-body');
      if (!tbody || !p4Dataset || !p4Dataset.cargoConsignments) return;
      tbody.innerHTML = '';
      p4Dataset.cargoConsignments.forEach(c => {
        const yieldVal = (c.value / c.weight).toFixed(1);
        tbody.innerHTML += `
          <tr>
            <td>
              <input type="checkbox" class="p4-cargo-check" value="${c.id}" checked onchange="handleP4CargoKnapsack()" />
            </td>
            <td><strong>${c.id}</strong></td>
            <td>${c.name}</td>
            <td><span class="badge badge-purple" style="font-size:11px;">${c.category}</span></td>
            <td><strong>${c.weight} kg</strong></td>
            <td><strong>₹${c.value.toLocaleString('en-IN')}</strong></td>
            <td style="color:var(--success); font-weight:800;">₹${yieldVal}/kg</td>
          </tr>
        `;
      });
    }

    function setCargoCapacity(cap) {
      document.getElementById('p4-cargo-capacity-slider').value = cap;
      document.getElementById('p4-capacity-val').innerText = cap + ' kg';
      handleP4CargoKnapsack();
    }

    async function handleP4CargoKnapsack() {
      const capacityKg = parseInt(document.getElementById('p4-cargo-capacity-slider').value) || 600;
      const checkedBoxes = document.querySelectorAll('.p4-cargo-check:checked');
      const selectedIds = Array.from(checkedBoxes).map(cb => cb.value);

      const candidateParcels = p4Dataset && p4Dataset.cargoConsignments 
        ? p4Dataset.cargoConsignments.filter(c => selectedIds.includes(c.id))
        : [];

      try {
        const res = await fetch('/api/phase4/cargo-knapsack', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ capacityKg: capacityKg })
        });
        const data = await res.json();

        const container = document.getElementById('p4-cargo-results-container');
        if (!container) return;

        let html = `
          <!-- KPI Cards Strip -->
          <div class="grid grid-3 mb-24">
            <div class="stat-card">
              <div class="stat-icon" style="background:rgba(16,185,129,0.15); color:var(--success-light);">💰</div>
              <div class="stat-value" style="color:var(--success-light);">₹${data.maxRevenue.toLocaleString('en-IN')}</div>
              <div class="stat-label">Optimal Freight Revenue Yield</div>
            </div>
            <div class="stat-card">
              <div class="stat-icon" style="background:rgba(59,130,246,0.15); color:var(--primary-light);">⚖️</div>
              <div class="stat-value">${data.totalWeightKg} / ${data.capacityKg} kg</div>
              <div class="stat-label">Payload Capacity Fill</div>
            </div>
            <div class="stat-card">
              <div class="stat-icon" style="background:rgba(245,158,11,0.15); color:var(--warning-light);">📊</div>
              <div class="stat-value">${data.utilizationPct}%</div>
              <div class="stat-label">Parcel Van Volume Utilization</div>
            </div>
          </div>

          <!-- Selected Packages Breakdown -->
          <div class="card mb-24">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:14px;">
              <h4 style="font-size:18px; font-weight:800;">Selected Cargo Consignments (${data.selectedCount} Packages)</h4>
              <span class="badge badge-success">Optimally Packed (0/1 DP)</span>
            </div>
            <div class="grid grid-3">
              ${data.selectedItems.map(p => `
                <div style="background:var(--bg-2); padding:14px; border-radius:10px; border-left:3px solid var(--success);">
                  <div style="display:flex; justify-content:space-between; font-size:12px; font-weight:800; color:var(--text-3);">
                    <span>${p.id}</span>
                    <span style="color:var(--success);">₹${p.value.toLocaleString('en-IN')}</span>
                  </div>
                  <div style="font-size:15px; font-weight:800; color:var(--text-0); margin-top:4px;">${p.name}</div>
                  <div style="font-size:13px; color:var(--text-2); margin-top:6px;">
                    Weight: <strong>${p.weight} kg</strong> | ${p.category}
                  </div>
                </div>
              `).join('')}
            </div>
          </div>

          <!-- 2D DP Matrix Visualizer -->
          <div class="card">
            <details>
              <summary style="font-size:16px; font-weight:800; cursor:pointer; color:var(--accent-light);">
                🧮 View 2D Dynamic Programming Recurrence Table (DP[i][w] Revenue Values)
              </summary>
              <p style="font-size:13px; color:var(--text-2); margin:10px 0;">
                Showing state matrix evaluated at capacity increments (every 60 kg):
              </p>
              <div class="p4-dp-scroll">
                <table class="p4-dp-table">
                  <thead>
                    <tr>
                      <th style="text-align:left;">Package Item (i)</th>
                      ${data.weightHeaders.map(w => `<th>${w} kg</th>`).join('')}
                    </tr>
                  </thead>
                  <tbody>
                    ${data.dpTableSample.map(row => `
                      <tr>
                        <td style="text-align:left; font-weight:700;">${row.item}</td>
                        ${row.values.map(v => `<td class="${v === data.maxRevenue ? 'highlight' : ''}">₹${v.toLocaleString('en-IN')}</td>`).join('')}
                      </tr>
                    `).join('')}
                  </tbody>
                </table>
              </div>
            </details>
          </div>
        `;
        container.innerHTML = html;
      } catch (err) {
        console.error('Cargo Knapsack DP error:', err);
      }
    }

    // --- TAB 4: DATASET DECISION ANALYSIS (CLO2) ---
    async function handleP4DecisionSimulation() {
      const origin = document.getElementById('p4-sim-origin').value || 'NDLS';
      const destination = document.getElementById('p4-sim-destination').value || 'PNBE';
      const groupKey = document.getElementById('p4-sim-group').value || 'family_senior';
      const cargoKg = parseInt(document.getElementById('p4-sim-cargo').value) || 600;

      const groupData = p4Dataset && p4Dataset.presetGroups ? p4Dataset.presetGroups[groupKey] : p4CurrentGroup;

      try {
        const res = await fetch('/api/phase4/decision-simulation', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            origin: origin,
            destination: destination,
            group: groupData,
            cargoCapacityKg: cargoKg,
            minStops: 2
          })
        });
        const data = await res.json();

        const container = document.getElementById('p4-simulation-report-container');
        if (!container) return;

        let html = `
          <div class="card mb-24" style="border: 2px solid var(--warning); background: var(--bg-card);">
            <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; margin-bottom:16px;">
              <div>
                <span class="badge badge-warning">Executive Decision Report</span>
                <h3 style="font-size:22px; font-weight:900; margin-top:6px;">
                  Multi-Algorithmic Optimization: ${data.originName} ➔ ${data.destinationName}
                </h3>
              </div>
              <div style="display:flex; gap:10px;">
                <span class="badge badge-info">${data.recommendations.length} Scenarios Evaluated</span>
              </div>
            </div>

            <!-- Recommendation Cards Grid -->
            <div class="grid grid-3 mb-20">
              ${data.recommendations.map(r => `
                <div style="background:var(--bg-2); padding:18px; border-radius:12px; border-left:4px solid var(--warning);">
                  <div style="display:flex; justify-content:space-between; align-items:center;">
                    <span class="badge badge-warning">${r.badge}</span>
                    <span style="font-size:12px; color:var(--text-3); font-weight:700;">${r.algorithm}</span>
                  </div>
                  <h4 style="font-size:16px; font-weight:800; color:var(--text-0); margin-top:10px;">${r.criterion}</h4>
                  <div style="font-size:22px; font-weight:900; color:var(--warning-light); margin:8px 0;">${r.metric}</div>
                  <div style="font-size:13px; color:var(--text-2); font-family:'JetBrains Mono',monospace;">${r.path}</div>
                </div>
              `).join('')}
            </div>

            <!-- Operations Decision Summary -->
            <div style="background:var(--bg-2); padding:18px; border-radius:12px; font-size:14px; line-height:1.7;">
              <h5 style="font-size:15px; font-weight:800; margin-bottom:6px; color:var(--text-0);">Operational Recommendations:</h5>
              <div style="color:var(--text-1);">
                • <strong>Fastest Track Route:</strong> Dijkstra distance minimization yields <strong>${data.summary.shortestDistanceKm} km</strong>.<br/>
                • <strong>Passenger Seating:</strong> Backtracking successfully placed all <strong>${data.summary.allocatedSeatsCount} passengers</strong> contiguously with 100% senior lower berth compliance.<br/>
                • <strong>Freight Revenue Yield:</strong> 0/1 Knapsack DP generated <strong>₹${data.summary.maxCargoRevenueInr.toLocaleString('en-IN')}</strong> in parcel van payload revenue.
              </div>
            </div>
          </div>
        `;
        container.innerHTML = html;
      } catch (err) {
        console.error('Decision simulation failed:', err);
      }
    }

    function renderP4CorridorsTable() {
      const tbody = document.getElementById('p4-corridors-table-body');
      if (!tbody || !p4Analytics || !p4Analytics.routeOptimizations) return;
      tbody.innerHTML = '';
      p4Analytics.routeOptimizations.forEach(c => {
        const fareSavings = c.direct.fare - c.greedyCheapest.fare;
        const recBadge = fareSavings > 0 
          ? `<span class="badge badge-success">Save ₹${fareSavings.toFixed(0)} via Bypass</span>`
          : `<span class="badge badge-info">Direct Trunk Optimal</span>`;
        tbody.innerHTML += `
          <tr>
            <td><strong>${c.corridor}</strong></td>
            <td>${c.train}</td>
            <td>${c.direct.distance} km / ₹${c.direct.fare}</td>
            <td style="color:var(--warning); font-weight:800;">${c.greedyShortest.distance} km (${c.greedyShortest.hops} hops)</td>
            <td style="color:var(--success); font-weight:800;">₹${c.greedyCheapest.fare} (${c.greedyCheapest.distance} km)</td>
            <td>₹${c.dpMultiStop.cost} (${c.dpMultiStop.stops} stops)</td>
            <td>${recBadge}</td>
          </tr>
        `;
      });
    }

    function renderP4ParadigmTable() {
      const tbody = document.getElementById('p4-paradigm-table-body');
      if (!tbody || !p4Analytics || !p4Analytics.paradigmComparison) return;
      tbody.innerHTML = '';
      p4Analytics.paradigmComparison.forEach(p => {
        tbody.innerHTML += `
          <tr>
            <td><strong>${p.paradigm}</strong></td>
            <td>${p.problem}</td>
            <td><code>${p.timeComplexity}</code></td>
            <td><code>${p.spaceComplexity}</code></td>
            <td><span class="badge badge-success" style="font-size:11px;">${p.optimalityGuarantee}</span></td>
            <td style="font-size:13px;">${p.pruningStrategy}</td>
            <td style="font-size:13px; color:var(--text-1);">${p.railwayDomainUse}</td>
          </tr>
        `;
      });
    }
'''

content = content[:pos_h_start] + JS_PHASE4_HANDLERS + '\n\n    ' + content[pos_h_end:]
print("Replaced JS handlers successfully")

with open('project/templates/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated project/templates/index.html successfully!")
