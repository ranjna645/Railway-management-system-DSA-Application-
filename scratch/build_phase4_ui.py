# Helper script to assemble Phase 4 HTML and JS in index.html
import os

HTML_PHASE4_PAGE = '''
        <!-- ============================================================ -->
        <!-- 5. PHASE 4: OPTIMIZATION & DECISION SUITE (CLO2) -->
        <!-- ============================================================ -->
        <div id="page-phase4" class="page-view">
          <!-- Header Banner -->
          <div class="card mb-24" style="background: linear-gradient(135deg, var(--bg-card) 0%, var(--bg-2) 100%); border-left: 5px solid var(--warning);">
            <div style="display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 14px;">
              <div>
                <div style="display: flex; align-items: center; gap: 8px; flex-wrap: wrap; margin-bottom: 8px;">
                  <span class="badge badge-warning">Phase 4</span>
                  <span class="badge badge-purple">CLO2: Data Optimization</span>
                  <span class="badge badge-info">Dijkstra.py (Greedy)</span>
                  <span class="badge badge-success">DynamicProgramming.py (DP)</span>
                  <span class="badge badge-accent">Backtracking.py (CSP)</span>
                </div>
                <h2 style="font-size: 26px; font-weight: 900; color: var(--text-0);">
                  Algorithmic Problem Solving for Data Optimization
                </h2>
                <p style="font-size: 15px; color: var(--text-2); margin-top: 6px; max-width: 900px;">
                  Comprehensive optimization suite: Greedy shortest-path with Min-Heap, Dynamic Programming multi-stop layovers & 0/1 cargo knapsack, and Backtracking coach berth constraint allocation integrated into complete fleet decision analytics.
                </p>
              </div>
              <div style="display: flex; gap: 10px;">
                <button class="btn btn-warning" onclick="loadPhase4Dashboard()">🔄 Refresh Phase 4</button>
              </div>
            </div>
          </div>

          <!-- KPI Summary Strip -->
          <div class="p3-kpi-grid mb-24">
            <div class="p3-kpi-card">
              <div class="p3-kpi-top">
                <span class="p3-kpi-label">Network Scale</span>
                <div class="p3-kpi-icon" style="background: rgba(245, 158, 11, 0.15); color: var(--warning-light);">🧭</div>
              </div>
              <div class="p3-kpi-val" id="p4-kpi-stations">15 Junctions</div>
              <div class="p3-kpi-sub">20 Corridors (Greedy Choice)</div>
            </div>
            <div class="p3-kpi-card">
              <div class="p3-kpi-top">
                <span class="p3-kpi-label">Bypass Savings</span>
                <div class="p3-kpi-icon" style="background: rgba(16, 185, 129, 0.15); color: var(--success-light);">⚡</div>
              </div>
              <div class="p3-kpi-val" id="p4-kpi-savings">₹390 / pass</div>
              <div class="p3-kpi-sub">Dijkstra Least-Fare vs Express</div>
            </div>
            <div class="p3-kpi-card">
              <div class="p3-kpi-top">
                <span class="p3-kpi-label">Cargo Revenue</span>
                <div class="p3-kpi-icon" style="background: rgba(59, 130, 246, 0.15); color: var(--primary-light);">📦</div>
              </div>
              <div class="p3-kpi-val" id="p4-kpi-cargo">₹1,65,000</div>
              <div class="p3-kpi-sub">93.3% Van Weight (0/1 DP)</div>
            </div>
            <div class="p3-kpi-card">
              <div class="p3-kpi-top">
                <span class="p3-kpi-label">Senior LB Match</span>
                <div class="p3-kpi-icon" style="background: rgba(168, 85, 247, 0.15); color: var(--purple);">💺</div>
              </div>
              <div class="p3-kpi-val" id="p4-kpi-seniors">100.0%</div>
              <div class="p3-kpi-sub">Backtracking Constraint Satisfied</div>
            </div>
          </div>

          <!-- Phase 4 Tabs Bar -->
          <div class="p4-tabs-bar">
            <button class="p4-tab-btn active" id="p4-tab-route-btn" onclick="switchPhase4Tab('route')">
              <span>🧭</span> 1. Route Optimization (Greedy vs DP)
            </button>
            <button class="p4-tab-btn" id="p4-tab-seating-btn" onclick="switchPhase4Tab('seating')">
              <span>💺</span> 2. Coach Berth Allocation (Backtracking)
            </button>
            <button class="p4-tab-btn" id="p4-tab-cargo-btn" onclick="switchPhase4Tab('cargo')">
              <span>📦</span> 3. Cargo Payload Knapsack (DP)
            </button>
            <button class="p4-tab-btn" id="p4-tab-decision-btn" onclick="switchPhase4Tab('decision')">
              <span>📊</span> 4. Decision Analysis & Paradigm Matrix (CLO2)
            </button>
          </div>

          <!-- ========================================== -->
          <!-- TAB 1: ROUTE OPTIMIZATION (GREEDY VS DP)   -->
          <!-- ========================================== -->
          <div class="p4-tab-pane active" id="p4-section-route">
            <div class="card mb-24">
              <div class="card-header">
                <div class="card-title"><span>🧭</span> Multi-Criteria Route Optimization</div>
                <span class="badge badge-warning">Dijkstra & Dynamic Programming</span>
              </div>
              <p style="color: var(--text-2); font-size: 15px; margin-bottom: 20px;">
                Greedy choice property finds mathematically optimal shortest track distance and lowest ticket fare via edge relaxation, while Dynamic Programming solves constrained multi-stop journeys with memoized overlapping subproblems.
              </p>
              
              <div class="grid grid-3 mb-16">
                <div>
                  <label>Origin Junction</label>
                  <select class="select" id="p4-route-origin" onchange="handleP4RouteOptimize()"></select>
                </div>
                <div>
                  <label>Destination Junction</label>
                  <select class="select" id="p4-route-destination" onchange="handleP4RouteOptimize()"></select>
                </div>
                <div>
                  <label>Mandatory Intermediate Stops (DP Layover Constraint)</label>
                  <div style="display: flex; align-items: center; gap: 12px; margin-top: 6px;">
                    <input type="range" id="p4-route-minstops" min="1" max="4" value="2" style="flex: 1;" oninput="document.getElementById('p4-minstops-val').innerText = this.value; handleP4RouteOptimize();" />
                    <span class="badge badge-purple" id="p4-minstops-val" style="font-size: 14px; width: 30px; text-align: center;">2</span>
                  </div>
                </div>
              </div>

              <button class="btn btn-warning btn-lg" style="width: 100%;" onclick="handleP4RouteOptimize()">⚡ Compute Optimal Routes & Decision Analysis</button>
            </div>

            <!-- Route Result Cards -->
            <div id="p4-route-results-container">
              <!-- Rendered via JS -->
            </div>
          </div>

          <!-- ========================================== -->
          <!-- TAB 2: COACH BERTH ALLOCATION (BACKTRACKING)-->
          <!-- ========================================== -->
          <div class="p4-tab-pane" id="p4-section-seating">
            <div class="card mb-24">
              <div class="card-header">
                <div class="card-title"><span>💺</span> Coach Berth Allocation (Backtracking CSP Solver)</div>
                <span class="badge badge-purple">Constraint Satisfaction with State Rollback</span>
              </div>
              <p style="color: var(--text-2); font-size: 15px; margin-bottom: 20px;">
                Recursively allocates contiguous coach berths for passenger groups while enforcing Indian Railways constraints: 
                <strong>1. Contiguous seating in same bay</strong>, <strong>2. Senior citizens (Age ≥ 60) assigned Lower Berth (LB)</strong>, and <strong>3. Collision-free placement on unreserved seats</strong> with instant state restoration on dead-ends.
              </p>

              <!-- Controls Strip -->
              <div class="grid grid-3 mb-16">
                <div>
                  <label>Select Train Fleet Corridor (Loads Actual Seat Occupancy)</label>
                  <select class="select" id="p4-seating-train-select" onchange="handleP4TrainChange()"></select>
                </div>
                <div>
                  <label>Preset Passenger Groups</label>
                  <div style="display: flex; gap: 8px; margin-top: 4px; flex-wrap: wrap;">
                    <button class="btn btn-sm btn-outline" onclick="loadP4GroupPreset('family_senior')">👨‍👩‍👧‍👦 Family with Seniors</button>
                    <button class="btn btn-sm btn-outline" onclick="loadP4GroupPreset('business_delegation')">💼 Business Team</button>
                    <button class="btn btn-sm btn-outline" onclick="loadP4GroupPreset('tourist_couple')">👫 Tourist Couple</button>
                  </div>
                </div>
                <div>
                  <label>Constraint Configuration</label>
                  <div style="margin-top: 8px; display: flex; align-items: center; gap: 10px;">
                    <input type="checkbox" id="p4-require-contiguous" checked style="width: 18px; height: 18px;" />
                    <label for="p4-require-contiguous" style="font-size: 14px; font-weight: 700; cursor: pointer;">Enforce Contiguous / Same-Bay Seating</label>
                  </div>
                </div>
              </div>

              <!-- Group Passenger Builder Table -->
              <div class="card mb-20" style="background: var(--bg-2); border: 1px solid var(--border);">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 12px;">
                  <h4 style="font-size: 16px; font-weight: 800;">Passenger Manifest to Allocate (<span id="p4-group-count">4</span> Members)</h4>
                  <button class="btn btn-sm btn-primary" onclick="addP4Passenger()">+ Add Passenger</button>
                </div>
                <div class="p3-table-wrapper">
                  <table class="p3-table" id="p4-passenger-table">
                    <thead>
                      <tr>
                        <th>#</th>
                        <th>Passenger Name</th>
                        <th>Age</th>
                        <th>Berth Preference</th>
                        <th>Priority Constraint</th>
                        <th>Action</th>
                      </tr>
                    </thead>
                    <tbody id="p4-passenger-table-body">
                      <!-- Rendered via JS -->
                    </tbody>
                  </table>
                </div>
              </div>

              <button class="btn btn-primary btn-lg" style="width: 100%;" onclick="handleP4SeatAllocation()">▶️ Run Backtracking Solver & Assign Coach Berths</button>
            </div>

            <!-- Coach Seat Matrix Visualization -->
            <div class="card mb-24">
              <div style="display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 12px; margin-bottom: 12px;">
                <div>
                  <h3 style="font-size: 19px; font-weight: 900;">AC 3-Tier / Sleeper Coach Berth Matrix (24 Berths in 3 Bays)</h3>
                  <p style="font-size: 14px; color: var(--text-2); margin-top: 4px;">
                    <strong>Tip:</strong> Click on ANY seat to toggle it between <span style="color:var(--error);">Reserved [Occupied]</span> and <span style="color:var(--accent);">Available [Free]</span> to test arbitrary coach layouts!
                  </p>
                </div>
                <div style="display: flex; gap: 14px; align-items: center; font-size: 13px; font-weight: 700;">
                  <span style="display: flex; align-items: center; gap: 6px;"><span style="width: 14px; height: 14px; border-radius: 4px; background: rgba(16,185,129,0.3); border: 1.5px solid var(--success);"></span> Group Allocated</span>
                  <span style="display: flex; align-items: center; gap: 6px;"><span style="width: 14px; height: 14px; border-radius: 4px; background: rgba(239,68,68,0.2); border: 1.5px solid var(--error);"></span> Occupied</span>
                  <span style="display: flex; align-items: center; gap: 6px;"><span style="width: 14px; height: 14px; border-radius: 4px; background: var(--bg-card); border: 1.5px solid var(--border);"></span> Available</span>
                </div>
              </div>

              <!-- 3-Bay Visual Coach Grid -->
              <div class="p4-coach-container" id="p4-coach-matrix-container">
                <!-- Rendered via JS -->
              </div>

              <!-- Allocation Steps Log -->
              <div id="p4-seating-steps-container" style="margin-top: 24px;"></div>
            </div>
          </div>

          <!-- ========================================== -->
          <!-- TAB 3: CARGO KNAPSACK (DYNAMIC PROGRAMMING)-->
          <!-- ========================================== -->
          <div class="p4-tab-pane" id="p4-section-cargo">
            <div class="card mb-24">
              <div class="card-header">
                <div class="card-title"><span>📦</span> Train Parcel Van Cargo Payload Optimization</div>
                <span class="badge badge-success">0/1 Knapsack Dynamic Programming</span>
              </div>
              <p style="color: var(--text-2); font-size: 15px; margin-bottom: 20px;">
                Express trains carry parcel vans with strict payload weight limits. The 0/1 Knapsack algorithm maximizes total freight revenue (₹) subject to capacity weight $W$, solving overlapping subproblems via a 2D Dynamic Programming matrix:
                <code style="background:var(--bg-3); padding:2px 8px; border-radius:6px; font-size:13px;">DP[i][w] = max(DP[i-1][w], DP[i-1][w - w_i] + v_i)</code>.
              </p>

              <div class="grid grid-2 mb-20">
                <div>
                  <label>Parcel Van Payload Capacity Limit (kg)</label>
                  <div style="display: flex; gap: 10px; margin-top: 6px; align-items: center;">
                    <input type="range" id="p4-cargo-capacity-slider" min="200" max="1000" step="50" value="600" style="flex: 1;" oninput="document.getElementById('p4-capacity-val').innerText = this.value + ' kg'; handleP4CargoKnapsack();" />
                    <span class="badge badge-info" id="p4-capacity-val" style="font-size: 15px; width: 90px; text-align: center;">600 kg</span>
                  </div>
                </div>
                <div>
                  <label>Quick Presets</label>
                  <div style="display: flex; gap: 8px; margin-top: 6px;">
                    <button class="btn btn-sm btn-outline" onclick="setCargoCapacity(400)">400 kg (Shatabdi Van)</button>
                    <button class="btn btn-sm btn-outline active" onclick="setCargoCapacity(600)">600 kg (Rajdhani Van)</button>
                    <button class="btn btn-sm btn-outline" onclick="setCargoCapacity(800)">800 kg (Heavy Freight)</button>
                  </div>
                </div>
              </div>

              <!-- Consignments Selection List -->
              <div class="card mb-20" style="background: var(--bg-2); border: 1px solid var(--border);">
                <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 12px;">
                  <h4 style="font-size: 16px; font-weight: 800;">Available Cargo Consignments Dataset (10 High-Priority Packages)</h4>
                  <span class="badge badge-accent">Total Candidate Pool: 1,290 kg / ₹2,49,000</span>
                </div>
                <div class="p3-table-wrapper">
                  <table class="p3-table" id="p4-cargo-table">
                    <thead>
                      <tr>
                        <th>Select</th>
                        <th>Pkg ID</th>
                        <th>Consignment Description</th>
                        <th>Category</th>
                        <th>Weight (kg)</th>
                        <th>Revenue Value (₹)</th>
                        <th>Yield (₹/kg)</th>
                      </tr>
                    </thead>
                    <tbody id="p4-cargo-table-body">
                      <!-- Rendered via JS -->
                    </tbody>
                  </table>
                </div>
              </div>

              <button class="btn btn-success btn-lg" style="width: 100%;" onclick="handleP4CargoKnapsack()">⚡ Solve 0/1 Knapsack DP & Maximize Freight Revenue</button>
            </div>

            <!-- Knapsack Results Container -->
            <div id="p4-cargo-results-container">
              <!-- Rendered via JS -->
            </div>
          </div>

          <!-- ========================================== -->
          <!-- TAB 4: DATASET DECISION ANALYSIS (CLO2)   -->
          <!-- ========================================== -->
          <div class="p4-tab-pane" id="p4-section-decision">
            <!-- Executive Scenario Simulator -->
            <div class="card mb-24" style="background: linear-gradient(135deg, var(--bg-card) 0%, var(--bg-2) 100%); border-left: 5px solid var(--warning);">
              <div class="card-header">
                <div class="card-title"><span>🚀</span> Integrated Algorithmic Decision Simulator</div>
                <span class="badge badge-warning">Full Workflow Demonstration</span>
              </div>
              <p style="color: var(--text-2); font-size: 15px; margin-bottom: 20px;">
                Executes all three algorithmic paradigms (Greedy, Dynamic Programming, Backtracking) in a unified workflow to generate an executive railway operations decision report for fleet dispatch and passenger booking.
              </p>

              <div class="grid grid-4 mb-20">
                <div>
                  <label>Origin Junction</label>
                  <select class="select" id="p4-sim-origin"></select>
                </div>
                <div>
                  <label>Destination Junction</label>
                  <select class="select" id="p4-sim-destination"></select>
                </div>
                <div>
                  <label>Passenger Group</label>
                  <select class="select" id="p4-sim-group">
                    <option value="family_senior">Family with Seniors (4 pax)</option>
                    <option value="business_delegation">Business Team (3 pax)</option>
                    <option value="tourist_couple">Tourist Couple (2 pax)</option>
                  </select>
                </div>
                <div>
                  <label>Parcel Van Capacity</label>
                  <select class="select" id="p4-sim-cargo">
                    <option value="400">400 kg (Light Express)</option>
                    <option value="600" selected>600 kg (Standard Van)</option>
                    <option value="800">800 kg (Heavy Van)</option>
                  </select>
                </div>
              </div>

              <button class="btn btn-warning btn-lg" style="width: 100%; font-size: 17px;" onclick="handleP4DecisionSimulation()">
                📊 Run Multi-Algorithmic Decision Simulation & Generate Report
              </button>
            </div>

            <!-- Simulation Output Report -->
            <div id="p4-simulation-report-container" class="mb-24">
              <!-- Rendered via JS -->
            </div>

            <!-- Fleet Corridor Efficiency Matrix -->
            <div class="card mb-24">
              <div class="card-header">
                <div class="card-title"><span>🚆</span> Fleet Corridor Optimization Matrix (Dataset Analysis)</div>
                <span class="badge badge-info">Direct Train vs Dijkstra Shortest vs DP Multi-Stop</span>
              </div>
              <p style="color: var(--text-2); font-size: 15px; margin-bottom: 18px;">
                Comparative evaluation across the 8-train fleet corridors showing distance savings, least-fare bypass options, and multi-stop tourist layovers:
              </p>
              <div class="p3-table-wrapper">
                <table class="p3-table" id="p4-corridors-table">
                  <thead>
                    <tr>
                      <th>Corridor</th>
                      <th>Fleet Train</th>
                      <th>Direct Train (km / ₹)</th>
                      <th>Greedy Shortest (Dijkstra)</th>
                      <th>Greedy Cheapest (Dijkstra Fare)</th>
                      <th>DP Multi-Stop (Min 2 Stops)</th>
                      <th>Algorithmic Recommendation</th>
                    </tr>
                  </thead>
                  <tbody id="p4-corridors-table-body">
                    <!-- Rendered via JS -->
                  </tbody>
                </table>
              </div>
            </div>

            <!-- Algorithmic Paradigm Comparison Matrix -->
            <div class="card mb-24">
              <div class="card-header">
                <div class="card-title"><span>🧠</span> Algorithmic Paradigms Comparison Matrix (Big-O & Theory)</div>
                <span class="badge badge-purple">Greedy vs Dynamic Programming vs Backtracking</span>
              </div>
              <div class="p3-table-wrapper">
                <table class="p3-table" id="p4-paradigm-table">
                  <thead>
                    <tr>
                      <th>Paradigm</th>
                      <th>Problem Solved</th>
                      <th>Time Complexity</th>
                      <th>Space Complexity</th>
                      <th>Optimality Guarantee</th>
                      <th>Pruning / State Strategy</th>
                      <th>Railway Domain Real-World Impact</th>
                    </tr>
                  </thead>
                  <tbody id="p4-paradigm-table-body">
                    <!-- Rendered via JS -->
                  </tbody>
                </table>
              </div>
            </div>

          </div>
        </div>
        <!-- END OF PAGE-PHASE4 -->

        <!-- Backward Compatibility Aliases -->
        <div id="page-route-finder" class="page-view" style="display: none;"></div>
        <div id="page-seat-allocation" class="page-view" style="display: none;"></div>
'''

print('HTML snippet prepared successfully!')
