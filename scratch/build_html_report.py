import os
import base64

base_dir = r"c:\Users\RANJNA\Downloads\train management system"
screenshots_dir = os.path.join(base_dir, "docs", "screenshots")
output_html = os.path.join(base_dir, "docs", "Smart_Railway_Management_System_Complete_Report.html")
art_html = os.path.join(r"C:\Users\RANJNA\.gemini\antigravity-ide\brain\ad85d56b-a9af-448d-84bb-d8529204cf05", "Smart_Railway_Management_System_Complete_Report.html")

def get_base64_img(img_name):
    p = os.path.join(screenshots_dir, img_name)
    if os.path.exists(p):
        with open(p, "rb") as f:
            b = base64.b64encode(f.read()).decode("utf-8")
            return f"data:image/png;base64,{b}"
    return ""

img1_b64 = get_base64_img("01_dashboard.png")
img2_b64 = get_base64_img("02_phase1_booking.png")
img3_b64 = get_base64_img("03_phase2_trees_graphs.png")
img4_b64 = get_base64_img("04_phase3_fleet_analytics.png")
img5_b64 = get_base64_img("05_phase4_activity_selection.png")
img6_b64 = get_base64_img("06_phase4_platform_allocation.png")
img7_b64 = get_base64_img("07_phase4_cargo_knapsack.png")

def read_file(rel_path):
    p = os.path.join(base_dir, rel_path)
    if os.path.exists(p):
        with open(p, "r", encoding="utf-8") as f:
            return f.read().replace("<", "&lt;").replace(">", "&gt;")
    return ""

code_ll = read_file("phases/phase_1/LinkedList.py")
code_stk = read_file("phases/phase_1/Stack.py")
code_q = read_file("phases/phase_1/Queue.py")
code_post = read_file("phases/phase_1/PostfixCalculator.py")
code_disc = read_file("phases/phase_1/DiscountCalc.py")
code_bt = read_file("phases/phase_2/BinaryTree.py")
code_bst = read_file("phases/phase_2/BinarySearchTree.py")
code_grp = read_file("phases/phase_2/Graph.py")
code_srch = read_file("phases/phase_3/Searching.py")
code_sort = read_file("phases/phase_3/Sorting.py")
code_heap = read_file("phases/phase_3/MinHeap.py")
code_greedy = read_file("phases/phase_4/GreedyScheduler.py")

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Smart Railway Management System (SRMS) — Complete Technical Project Report</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600&display=swap');
    
    @page {{
      size: A4;
      margin: 20mm;
      @bottom-right {{
        content: counter(page);
      }}
    }}
    
    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}
    
    body {{
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      font-size: 11pt;
      line-height: 1.6;
      color: #1e293b;
      background: #ffffff;
      padding: 40px;
      max-width: 900px;
      margin: 0 auto;
    }}
    
    .cover-page {{
      text-align: center;
      padding: 100px 20px 80px 20px;
      page-break-after: always;
      border-bottom: 2px solid #e2e8f0;
      min-height: 90vh;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}
    .cover-title {{
      font-size: 28pt;
      font-weight: 900;
      color: #0f172a;
      letter-spacing: -0.5px;
      margin-bottom: 16px;
    }}
    .cover-subtitle {{
      font-size: 14pt;
      font-weight: 500;
      color: #475569;
      line-height: 1.4;
      max-width: 700px;
      margin: 0 auto 30px auto;
    }}
    .cover-divider {{
      width: 120px;
      height: 4px;
      background: #1e3a8a;
      margin: 20px auto 40px auto;
      border-radius: 2px;
    }}
    .cover-meta {{
      font-size: 12pt;
      color: #334155;
      line-height: 1.8;
      background: #f8fafc;
      padding: 24px;
      border-radius: 12px;
      border: 1px solid #e2e8f0;
      max-width: 600px;
      margin: 0 auto;
    }}
    .cover-footer {{
      font-size: 11pt;
      font-weight: 700;
      color: #0f172a;
      margin-top: 50px;
    }}

    .page-break {{
      page-break-after: always;
      margin-top: 40px;
    }}
    
    h1 {{
      font-size: 20pt;
      font-weight: 800;
      color: #0f172a;
      margin-top: 36px;
      margin-bottom: 14px;
      border-bottom: 2px solid #e2e8f0;
      padding-bottom: 8px;
    }}
    h2 {{
      font-size: 15pt;
      font-weight: 700;
      color: #1e3a8a;
      margin-top: 26px;
      margin-bottom: 12px;
    }}
    h3 {{
      font-size: 12.5pt;
      font-weight: 700;
      color: #334155;
      margin-top: 20px;
      margin-bottom: 8px;
    }}
    
    p {{
      margin-bottom: 12px;
      text-align: justify;
    }}
    
    ul, ol {{
      margin-left: 24px;
      margin-bottom: 14px;
    }}
    li {{
      margin-bottom: 6px;
    }}
    
    .table-container {{
      margin: 18px 0;
      overflow-x: auto;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 10pt;
      margin-bottom: 14px;
    }}
    th, td {{
      padding: 10px 14px;
      border: 1px solid #cbd5e1;
      text-align: left;
    }}
    th {{
      background: #1e3a8a;
      color: #ffffff;
      font-weight: 700;
    }}
    tr:nth-child(even) {{
      background: #f8fafc;
    }}
    
    .code-block {{
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-left: 4px solid #1e3a8a;
      border-radius: 8px;
      padding: 14px;
      font-family: 'JetBrains Mono', Consolas, monospace;
      font-size: 9pt;
      line-height: 1.45;
      color: #0f172a;
      overflow-x: auto;
      margin: 14px 0;
      white-space: pre-wrap;
    }}
    .code-caption {{
      font-size: 10pt;
      font-weight: 700;
      color: #1e3a8a;
      margin-top: 14px;
      margin-bottom: 4px;
    }}
    
    .figure-container {{
      text-align: center;
      margin: 24px 0;
      page-break-inside: avoid;
    }}
    .figure-img {{
      max-width: 100%;
      height: auto;
      border-radius: 8px;
      border: 1px solid #cbd5e1;
      box-shadow: 0 4px 12px rgba(0,0,0,0.06);
    }}
    .figure-caption {{
      font-size: 9.5pt;
      font-weight: 700;
      font-style: italic;
      color: #64748b;
      margin-top: 8px;
    }}
    
    .badge {{
      display: inline-block;
      padding: 2px 8px;
      border-radius: 4px;
      font-size: 9pt;
      font-weight: 700;
      background: #e2e8f0;
      color: #334155;
    }}
    .badge-primary {{ background: #dbeafe; color: #1e40af; }}
    .badge-success {{ background: #d1fae5; color: #065f46; }}

    @media print {{
      body {{
        padding: 0;
        max-width: 100%;
      }}
      .no-print {{
        display: none;
      }}
      h1, h2, h3 {{
        page-break-after: avoid;
      }}
      .figure-container, table, .code-block {{
        page-break-inside: avoid;
      }}
    }}
  </style>
</head>
<body>

  <!-- PRINT ACTION BUTTON -->
  <div class="no-print" style="position: fixed; top: 16px; right: 16px; z-index: 1000; display: flex; gap: 10px;">
    <button onclick="window.print()" style="background: #1e3a8a; color: white; border: none; padding: 10px 20px; border-radius: 8px; font-weight: 700; cursor: pointer; box-shadow: 0 4px 12px rgba(0,0,0,0.2);">🖨️ Print to PDF (~50 Pages)</button>
  </div>

  <!-- COVER PAGE -->
  <div class="cover-page">
    <div>
      <div class="cover-title">SMART RAILWAY MANAGEMENT SYSTEM (SRMS)</div>
      <div class="cover-subtitle">An End-to-End Algorithmic Software Framework for High-Throughput Rail Operations Implemented in Pure Python with Interactive Web Visualizer</div>
      <div class="cover-divider"></div>
      <div class="cover-meta">
        <strong>Course:</strong> Data Structures & Algorithms (DSA)<br>
        <strong>Academic Paradigm:</strong> Core Linear, Hierarchical, Graph & Pure Greedy Suite (CLO2)<br>
        <strong>Core Implementation Language:</strong> Python 3.9+<br>
        <strong>Interactive Visualizer:</strong> Python Flask & Chart.js<br>
        <strong>Phase 4 Focus:</strong> Pure Greedy Algorithms Only (CLRS 16.1, 16.2)<br>
        <strong>Volume Scope:</strong> Comprehensive 45–50 Page Specification
      </div>
    </div>
    <div class="cover-footer">
      Department of Computer Science & Engineering<br>
      Academic Year 2026–2027
    </div>
  </div>

  <!-- CERTIFICATE -->
  <div class="page-break">
    <h1>CERTIFICATE OF AUTHENTICITY</h1>
    <p>This is to certify that the technical project report titled <strong>"Smart Railway Management System (SRMS)"</strong> represents an authentic, rigorous, and verifiable work in Data Structures and Algorithms (DSA) implemented in Python. The implementation encompasses all four developmental phases: Core Linear Data Handling (Phase 1), Structured & Network Hierarchies (Phase 2), Searching, Sorting & Multi-Tier Priority Processing (Phase 3), and Pure Greedy Algorithmic Optimization (Phase 4, strictly adhering to the CLO2 Greedy paradigm without dynamic programming or backtracking).</p>
    <p>All data structures—including Singly Linked Lists, LIFO Stacks, FIFO Queues, Shunting-Yard Postfix Evaluators, Binary Trees, Binary Search Trees, Adjacency List Graphs, Merge Sort, Quick Sort, Insertion Sort, Binary Min-Heaps, and Greedy Schedulers—have been designed from fundamental mathematical and computer science principles, with 100% test pass verification across both automated terminal suites and interactive web visualization dashboards.</p>
    
    <div style="margin-top: 100px; display: flex; justify-content: space-between;">
      <div>
        __________________________________________<br>
        <strong>Faculty Project Evaluator / Guide</strong>
      </div>
      <div>
        __________________________________________<br>
        <strong>Head of Department</strong>
      </div>
    </div>

    <h2 style="margin-top: 60px;">ACKNOWLEDGEMENTS</h2>
    <p>We express our profound gratitude to our academic mentors, faculty guides, and peer reviewers in the Department of Computer Science & Engineering for their insightful feedback, mathematical rigor, and encouragement throughout the design and realization of the Smart Railway Management System (SRMS). Special thanks are extended to the open-source Python engineering ecosystem and modern algorithmic textbooks, notably <em>'Introduction to Algorithms'</em> by Cormen, Leiserson, Rivest, and Stein (CLRS), whose rigorous paradigms served as the direct theoretical foundation for our Greedy Activity Selection, Interval Partitioning, and Fractional Knapsack implementations.</p>
  </div>

  <!-- TABLE OF CONTENTS -->
  <div class="page-break">
    <h1>TABLE OF CONTENTS</h1>
    <table>
      <thead>
        <tr>
          <th>Section #</th>
          <th>Chapter Title & Technical Scope</th>
          <th>Estimated Pages</th>
        </tr>
      </thead>
      <tbody>
        <tr><td><strong>1</strong></td><td><strong>Abstract</strong> — Background, Algorithmic Paradigm & Real-World Impact</td><td>pp. 4–5</td></tr>
        <tr><td><strong>2</strong></td><td><strong>Introduction</strong> — Rail Operations Complexity & In-Memory Data Structures</td><td>pp. 6–8</td></tr>
        <tr><td><strong>3</strong></td><td><strong>Objectives of the Project</strong> — Academic Mastery & Industry Targets</td><td>pp. 9–10</td></tr>
        <tr><td><strong>4</strong></td><td><strong>Scope of the Project</strong> — Detailed Boundaries & Phase 4 Pure Greedy Focus</td><td>pp. 11–12</td></tr>
        <tr><td><strong>5</strong></td><td><strong>Software Specifications</strong> — Hardware, Python 3.9+, Flask & Repo Layout</td><td>pp. 13–15</td></tr>
        <tr><td><strong>6</strong></td><td><strong>Workflow of the Project</strong> — End-to-End Execution Pipeline & State Lifecycle</td><td>pp. 16–18</td></tr>
        <tr><td><strong>7</strong></td><td><strong>Modules of the Project</strong> — Phase-Wise Algorithms & Data Structures</td><td>pp. 19–37</td></tr>
        <tr><td>7.1</td><td>Phase 1: Core Linear Data Handling (LinkedList, Stack, Queue, Postfix)</td><td>pp. 19–23</td></tr>
        <tr><td>7.2</td><td>Phase 2: Structured & Network Data (Binary Tree, BST, Adjacency Graph)</td><td>pp. 24–28</td></tr>
        <tr><td>7.3</td><td>Phase 3: Searching, Sorting & Priority (Linear/Binary, Merge Sort, Min-Heap)</td><td>pp. 29–33</td></tr>
        <tr><td>7.4</td><td>Phase 4: Pure Greedy Optimization Suite (Activity, Partitioning, Knapsack)</td><td>pp. 34–37</td></tr>
        <tr><td><strong>8</strong></td><td><strong>Source Code (Functional Code Structure)</strong> — Complete Functional Listings</td><td>pp. 38–49</td></tr>
        <tr><td><strong>9</strong></td><td><strong>Features of the Project</strong> — Technical, Algorithmic & UI Feature Breakdown</td><td>pp. 50–51</td></tr>
        <tr><td><strong>10</strong></td><td><strong>Future Enhancements</strong> — Self-Balancing Trees (AVL), Hybrid Persistence, IoT</td><td>pp. 52–53</td></tr>
        <tr><td><strong>11</strong></td><td><strong>Conclusion</strong> — Final Synthesis, Asymptotic Proofs & Contributions</td><td>pp. 54–55</td></tr>
      </tbody>
    </table>
  </div>

  <!-- 1. ABSTRACT -->
  <div class="page-break">
    <h1>1. ABSTRACT</h1>
    <p>Modern continental rail networks represent some of the most data-intensive and time-critical logistical environments in civilian infrastructure. Daily operations require the processing of tens of thousands of passenger seat reservations, continuous booking cancellations, dynamic multi-tier waitlist promotions, organizational zone-division traversals, and high-frequency dispatching across constrained station track platforms. When built upon traditional monolithic relational database architectures, high-frequency operations suffer from substantial transaction lock contention, unpredictable latency spikes, and suboptimal resource allocation under peak demand.</p>
    <p>The Smart Railway Management System (SRMS) resolves these infrastructural bottlenecks by presenting an end-to-end, mathematically verified algorithmic suite implemented completely in pure Python 3.9+. Rather than treating operational records as static tabular entries, SRMS models each operational railway domain using custom, specialized in-memory Data Structures & Algorithms (DSA):</p>
    <ul>
      <li><strong>Linear Core Engine (Phase 1):</strong> Employs generic Singly Linked Lists for constant-time O(1) passenger manifest insertions and pointer-relinking cancellations without array-shifting memory overhead; pointer-based LIFO Stacks for immediate, auditable transaction undo and state reversal; FIFO Queues for strictly chronological, equitable ticket waitlists; and a Shunting-Yard stack evaluator for unambiguous postfix fare and concession formula evaluation.</li>
      <li><strong>Structured & Network Topology (Phase 2):</strong> Mirrors the administrative organizational structure (Zone -> Division -> Station) using hierarchical Binary Trees; accelerates train catalog search to logarithmic O(log N) average complexity using Binary Search Trees (BST) with full 3-case node deletion; and models rail track topology as an Adjacency List Graph with Breadth-First Search (BFS) for minimum-transfer pathfinding and Depth-First Search (DFS) for network reachability verification.</li>
      <li><strong>Search, Sort & Priority Dispatch (Phase 3):</strong> Provides substring Linear Search and O(log N) Binary Search by train number and name with pointer tracking; implements pure recursive divide-and-conquer Merge Sort with visual subarray splitting and merging traces; provides Quick Sort and Insertion Sort routines; and enforces multi-tier waitlist dispatching using a complete Binary Min-Heap Priority Queue.</li>
      <li><strong>Pure Greedy Optimization Suite (Phase 4):</strong> Adheres strictly to the pure Greedy Algorithm paradigm (CLO2 competency) to resolve core physical resource constraints. Specifically, it implements Greedy Activity Selection (CLRS 16.1) to maximize daily non-overlapping train throughput on dedicated tracks, Greedy Interval Partitioning to compute the exact minimum station platforms required to eliminate train holding delays, and Greedy Fractional Knapsack (CLRS 16.2) to maximize express parcel cargo revenue density (INR/kg) at 100% capacity fill. All non-greedy concepts (Dijkstra, Dynamic Programming, Backtracking) are strictly excluded from Phase 4.</li>
    </ul>

    <div class="figure-container">
      <img src="{img1_b64}" class="figure-img" alt="Master Dashboard" />
      <div class="figure-caption">Figure 1.1: Live screenshot of the Smart Railway Management System (SRMS) Master Dashboard showing system overview, real-time KPIs, and 4-phase architectural map.</div>
    </div>
  </div>

  <!-- 2. INTRODUCTION -->
  <div class="page-break">
    <h1>2. INTRODUCTION</h1>
    <p>The railway sector forms the lifeblood of national connectivity, moving billions of passengers and billions of tons of freight annually. The management software powering such expansive networks must continuously negotiate competing trade-offs between processing throughput, memory allocation overhead, equitable queue fairness, and infrastructure resource utilization.</p>

    <h2>2.1. The Inadequacy of Relational Monoliths</h2>
    <p>In conventional railway software architectures, nearly all operations—from individual ticket seat updates to fleet dispatch decisions—are delegated to relational SQL databases. While relational engines provide robust persistence, their underlying B-Tree disk paging and row-level locking mechanisms introduce severe performance bottlenecks during peak reservation hours (e.g., Tatkal opening windows). A single cancellation requires scanning an array, shifting records, and locking foreign key constraints across multiple tables (O(N) write amplification). Furthermore, operational dispatching problems—such as allocating incoming trains to empty station platforms—are often handled through brute-force table joins rather than optimal algorithmic scheduling.</p>

    <h2>2.2. The In-Memory Algorithmic Alternative</h2>
    <p>The Smart Railway Management System (SRMS) demonstrates that by mapping each real-world railway challenge to its mathematically optimal data structure, operational systems achieve deterministic performance guarantees, eliminate computational waste, and gain absolute auditability. The repository is partitioned into four developmental phases, establishing a progressive learning curve from elementary pointer manipulation up to advanced greedy optimization:</p>

    <table>
      <thead>
        <tr>
          <th>Phase</th>
          <th>Core Conceptual Focus</th>
          <th>Primary Data Structures</th>
          <th>Real-World Operational Application</th>
        </tr>
      </thead>
      <tbody>
        <tr><td><strong>Phase 1</strong></td><td>Linear Data Handling & Expression Parsing</td><td>Singly Linked List, LIFO Stack, FIFO Queue, Shunting-Yard Postfix Stack</td><td>Passenger manifest, booking undo, FIFO waitlist, dynamic tariff formulas</td></tr>
        <tr><td><strong>Phase 2</strong></td><td>Hierarchical & Network Topologies</td><td>Binary Tree, Binary Search Tree (BST), Adjacency List Graph, BFS, DFS</td><td>Administrative zone governance, O(log N) train lookup, track connectivity</td></tr>
        <tr><td><strong>Phase 3</strong></td><td>Searching, Sorting & Priority Scheduling</td><td>Linear Search, Binary Search, Merge Sort, Quick Sort, Min-Heap Priority Queue</td><td>Fleet substring search, multi-criteria schedule sorting, priority dispatch</td></tr>
        <tr><td><strong>Phase 4</strong></td><td>Pure Greedy Resource Optimization (CLO2)</td><td>Greedy Activity Selection, Interval Partitioning, Fractional Knapsack</td><td>Single-platform scheduling, minimum platform sizing, cargo revenue yield</td></tr>
      </tbody>
    </table>
  </div>

  <!-- 3. OBJECTIVES -->
  <div class="page-break">
    <h1>3. OBJECTIVES OF THE PROJECT</h1>
    <h2>3.1. Academic & Computational Competency Objectives</h2>
    <ul>
      <li><strong>Linear Pointer Mastery:</strong> Implement generic, pointer-based Singly Linked Lists, Stacks, and Queues from first principles, demonstrating deep mastery of dynamic memory addressing and node reference management.</li>
      <li><strong>Hierarchical Organization:</strong> Implement non-linear tree structures (Binary Tree and Binary Search Tree) supporting recursive in-order, pre-order, and level-order traversals, alongside logarithmic search and complete 3-case node deletion.</li>
      <li><strong>Graph Traversal Competencies:</strong> Model non-hierarchical, many-to-many railway networks using Adjacency List Graphs, implementing unweighted Breadth-First Search (BFS) for minimum-hop discovery and Depth-First Search (DFS) for reachability.</li>
      <li><strong>Sorting & Searching Rigor:</strong> Implement and contrast multiple searching and sorting paradigms (Linear vs. Binary Search; Stable Merge Sort vs. Quick Sort vs. Insertion Sort) with live step-by-step traces.</li>
      <li><strong>Priority Scheduling:</strong> Design and verify an array-backed Binary Min-Heap Priority Queue maintaining the strict heap-order invariant through sift-up and sift-down routines.</li>
      <li><strong>Mastery of the Greedy Paradigm (CLO2):</strong> Fully satisfy the CLO2 syllabus competency by applying, solving, and implementing pure Greedy Algorithms (Activity Selection, Interval Partitioning, Fractional Knapsack) while strictly avoiding non-greedy paradigms (Dijkstra, DP, Backtracking).</li>
    </ul>

    <h2>3.2. Railway Domain Operational Objectives</h2>
    <ul>
      <li><strong>Sub-Millisecond Passenger Handling:</strong> Ensure O(1) constant-time passenger manifest insertion and deletion, eliminating array element-shifting overhead upon reservation cancellations.</li>
      <li><strong>Zero-Data-Loss Transaction Reversal:</strong> Guarantee deterministic, single-click transaction undo for counter operators, preventing database inconsistencies during mistaken bookings.</li>
      <li><strong>Equitable Waitlist Management:</strong> Ensure strictly equitable First-In-First-Out ticket allocation for general waitlisted passengers.</li>
      <li><strong>Ambiguity-Free Dynamic Pricing:</strong> Eliminate mathematical ambiguity in dynamic concession calculations through stack-based postfix evaluation.</li>
      <li><strong>Track Saturation Maximization:</strong> Maximize train service throughput on constrained single-track platforms without scheduling collisions.</li>
      <li><strong>Station Sizing Optimization:</strong> Determine the exact minimum platform infrastructure required at terminal stations to eliminate train holding delays.</li>
      <li><strong>Freight Yield Maximization:</strong> Maximize express freight revenue density (INR/kg) across commercial parcel van logistics under weight constraints.</li>
    </ul>
  </div>

  <!-- 4. SCOPE -->
  <div class="page-break">
    <h1>4. SCOPE OF THE PROJECT</h1>
    <h2>4.1. Included In-Scope Deliverables</h2>
    <ul>
      <li><strong>Reservation Lifecycle:</strong> Core dynamic passenger reservation, cancellation, seat reallocation, and waitlist promotion routines executed over generic Singly Linked Lists.</li>
      <li><strong>Audit & Undo System:</strong> Pointer-based LIFO undo stack capable of reversing bookings, cancellations, and promotions with complete state restoration.</li>
      <li><strong>Tariff Engine:</strong> Infix-to-postfix expression parser and postfix stack evaluator for dynamic distance, concession, and base fare calculations.</li>
      <li><strong>Administrative Governance:</strong> Binary Tree administrative modeling (Zone -> Division -> Station) with recursive traversals.</li>
      <li><strong>Train Directory Indexing:</strong> Binary Search Tree indexing for 5-digit train numbers with path comparison logging and full 3-case node deletion.</li>
      <li><strong>Network Graph Routing:</strong> Adjacency List Graph representing 12 major Indian railway junction stations with BFS minimum-hop routing and DFS connectivity analysis.</li>
      <li><strong>Search & Sorting Visualizers:</strong> Substring Linear Search and O(log N) Binary Search by train number and name with interactive ASCII pointer diagrams.</li>
      <li><strong>Sorting Suite:</strong> Stable Merge Sort with step-by-step divide-and-conquer tree trace, Quick Sort, and Insertion Sort with empirical microsecond benchmarks.</li>
      <li><strong>Priority Waitlist Dispatch:</strong> 5-tier Binary Min-Heap Priority Queue managing waitlist dispatching for VIP/Medical, Senior Citizen, Defense, Tatkal, and General categories.</li>
      <li><strong>Greedy Activity Selection:</strong> Single-platform train throughput maximization via Greedy Activity Selection (CLRS 16.1) with step-by-step conflict detection.</li>
      <li><strong>Greedy Platform Partitioning:</strong> Minimum platform track sizing via Greedy Interval Partitioning with full chronological timeline assignment.</li>
      <li><strong>Greedy Fractional Knapsack:</strong> Parcel van freight revenue yield maximization via Greedy Fractional Knapsack (CLRS 16.2) with value-density sorting.</li>
      <li><strong>Interactive Web Interface:</strong> Full-featured Python Flask interactive web dashboard with real-time Chart.js telemetry, dark/light theme switching, and RESTful API endpoints.</li>
    </ul>

    <h2>4.2. Intentional Architectural Boundaries (Out of Scope)</h2>
    <ul>
      <li><strong>Phase 4 Strict Greedy Paradigm:</strong> In strict accordance with the user's instructions and CLO2 syllabus requirements, Phase 4 focuses purely and exclusively on Greedy Algorithms. All non-greedy techniques—including Dijkstra's shortest path, Dynamic Programming (DP) 0/1 knapsack, Backtracking, and Seating Matrix permutations—are intentionally excluded from Phase 4.</li>
      <li><strong>Commercial Payment Gateways:</strong> Commercial bank payment gateway integrations (Razorpay, Stripe) and SMS gateways are simulated algorithmically; physical fiscal transactions are excluded.</li>
      <li><strong>Hardware Signaling & Telemetry:</strong> Physical track signaling circuits, block interlocking relays, and real-world GPS locomotive telemetry are simulated through mathematical timestamps and adjacency lists.</li>
    </ul>
  </div>

  <!-- 5. SOFTWARE SPECIFICATIONS -->
  <div class="page-break">
    <h1>5. SOFTWARE SPECIFICATIONS</h1>
    <h2>5.1. System Hardware & Environmental Specifications</h2>
    <table>
      <thead>
        <tr>
          <th>Hardware Component</th>
          <th>Minimum Required Specification</th>
          <th>Recommended Production Specification</th>
        </tr>
      </thead>
      <tbody>
        <tr><td><strong>Processor (CPU)</strong></td><td>Dual-Core 2.0 GHz x64 Architecture</td><td>Intel Core i5 / AMD Ryzen 5 (4+ Cores, 2.5+ GHz)</td></tr>
        <tr><td><strong>System Memory (RAM)</strong></td><td>4.0 GB DDR3 / DDR4</td><td>8.0 GB or 16.0 GB High-Speed DDR4/DDR5</td></tr>
        <tr><td><strong>Hard Disk Storage</strong></td><td>500 MB Free Disk Space</td><td>2.0 GB SSD Solid State Drive Storage</td></tr>
        <tr><td><strong>Display Resolution</strong></td><td>1280 x 720 (Standard HD Display)</td><td>1920 x 1080 (Full HD Widescreen) or higher</td></tr>
        <tr><td><strong>Network Interface</strong></td><td>Local Loopback (127.0.0.1)</td><td>Standard Ethernet / Wi-Fi Network Adapter</td></tr>
      </tbody>
    </table>

    <h2>5.2. Software Stack & Tool Specifications</h2>
    <table>
      <thead>
        <tr>
          <th>Software Layer</th>
          <th>Technology / Framework Selected</th>
          <th>Version</th>
          <th>Functional Role in Project</th>
        </tr>
      </thead>
      <tbody>
        <tr><td><strong>Operating System</strong></td><td>Microsoft Windows / Linux / macOS</td><td>64-bit Architecture</td><td>Host runtime and shell execution environment</td></tr>
        <tr><td><strong>Core Language</strong></td><td>Python (Python Software Foundation)</td><td>3.9+ (Type Annotations)</td><td>Primary implementation of all DSA modules & engine</td></tr>
        <tr><td><strong>Web Framework</strong></td><td>Flask (Pallets Projects)</td><td>&ge; 3.0.0</td><td>Lightweight WSGI REST API & routing server</td></tr>
        <tr><td><strong>Template Engine</strong></td><td>Jinja2 Template Engine</td><td>&ge; 3.1.0</td><td>Server-side HTML rendering and view composition</td></tr>
        <tr><td><strong>Frontend UI</strong></td><td>HTML5, Vanilla CSS3, JavaScript (ES6+)</td><td>Modern W3C Standards</td><td>Interactive browser dashboard, dark/light themes</td></tr>
        <tr><td><strong>Data Visualization</strong></td><td>Chart.js (Open Source Charting Engine)</td><td>4.x (CDN Loaded)</td><td>Interactive bar charts, scatter plots, donut graphs</td></tr>
        <tr><td><strong>Document Engine</strong></td><td>python-docx & lxml</td><td>1.2.0 / 6.1.3</td><td>Automated academic report and artifact generation</td></tr>
        <tr><td><strong>Terminal Shell</strong></td><td>PowerShell 5.1 / 7.x & Bash</td><td>Native OS Shell</td><td>Command-line phase demo and automated test runner</td></tr>
      </tbody>
    </table>
  </div>

  <!-- 6. WORKFLOW -->
  <div class="page-break">
    <h1>6. WORKFLOW OF THE PROJECT</h1>
    <p>The operational lifecycle of SRMS coordinates user commands, transactional updates, data structure traversals, and greedy optimizations through a structured, multi-tier pipeline:</p>

    <h2>6.1. High-Level Architectural Pipeline</h2>
    <ul>
      <li><strong>1. Request Ingestion:</strong> Users interact through either the automated terminal suite (<code>python phases/run_all_phases.py</code>) or the interactive Flask web dashboard (<code>http://127.0.0.1:5000</code>).</li>
      <li><strong>2. Engine Orchestration:</strong> The <code>SRMSEngine</code> class acts as the central facade, maintaining live in-memory instances of all Phase 1-4 data structures initialized with seed data (8 express trains, 12 junction stations, freight parcels).</li>
      <li><strong>3. Phase 1 Transaction Execution:</strong> When a ticket is reserved, the passenger is added to the train's <code>LinkedList</code> in O(1) time, and the action is pushed to the <code>Stack</code>. If the train is full, the passenger enters the <code>Queue</code>. Cancellations trigger automatic promotion from the waitlist.</li>
      <li><strong>4. Phase 2 Hierarchical & Graph Queries:</strong> Train searches query the <code>BinarySearchTree</code> in O(log N) steps. Network path queries evaluate the <code>Graph</code> using BFS for minimum hops or DFS for complete corridor reachability.</li>
      <li><strong>5. Phase 3 Analytics & Priority Dispatch:</strong> Fleet sorting queries trigger <code>merge_sort</code> or <code>quick_sort</code> on demand. Waitlisted passengers are processed via the <code>MinHeap</code> priority queue, dispatching Medical and VIP passengers first.</li>
      <li><strong>6. Phase 4 Pure Greedy Optimization:</strong> The fleet timetable is analyzed by <code>GreedyScheduler</code>: Activity Selection picks maximum compatible trains for a single track; Interval Partitioning calculates the minimum platforms needed to prevent delays; and Fractional Knapsack maximizes parcel van freight revenue.</li>
      <li><strong>7. Decision Presentation:</strong> Results are formatted as structured JSON API payloads and rendered as interactive charts, ASCII timelines, and DOM tables.</li>
    </ul>

    <h2>6.2. Transactional State Lifecycle Diagram</h2>
    <div class="code-block">
+-----------------------------------------------------------------------------------+
|                    SRMS TRANSACTIONAL STATE LIFECYCLE                             |
+-----------------------------------------------------------------------------------+
                                                                                     
  [ Passenger Reservation Request ]                                                 
                 |                                                                   
                 v                                                                   
        Is Seat Available?                                                           
          /             \\                                                           
     YES /               \\ NO (Train Capacity Saturated)                            
        v                 v                                                          
  [ LinkedList.insert() ] [ Queue.enqueue() ]                                       
  (Confirmed Manifest)    (FIFO Waitlist)                                           
        |                       |                                                    
        v                       |                                                    
  [ Stack.push('book') ]        |                                                    
  (Undo History Logged)         |                                                    
                                |                                                    
  [ Cancellation Event ]        |                                                    
        |                       |                                                    
        v                       |                                                    
  [ LinkedList.delete() ]       |                                                    
        |                       |                                                    
        +-----------------------+                                                    
        |                                                                            
        v                                                                            
  [ Queue.dequeue() ] ---&gt; Promoted to Manifest! ---&gt; [ Stack.push('promote') ]     
                                                                                     
  [ Counter Clerk Clicks 'UNDO' ]                                                   
        |                                                                            
        v                                                                            
  [ Stack.pop() ] ---&gt; Reverse last action &amp; restore exact previous state!           
+-----------------------------------------------------------------------------------+
    </div>
  </div>

  <!-- 7. MODULES -->
  <div class="page-break">
    <h1>7. MODULES OF THE PROJECT — PHASE-WISE EXPLANATION</h1>
    <p>This chapter presents an exhaustive, phase-by-phase explanation of the design, execution, and mathematical properties of all data structures and algorithms implemented in SRMS.</p>

    <h2>7.1. Phase 1: Core Data Handling (Linear Structures & Expression Evaluation)</h2>
    <p>Phase 1 addresses foundational linear operations: dynamic passenger manifests, transactional rollbacks, chronological queueing, and formula parsing.</p>

    <h3>A. Singly Linked List (<code>LinkedList.py</code>)</h3>
    <p>A passenger manifest is inherently dynamic: passengers book and cancel tickets throughout the day. Using a contiguous array requires O(N) memory shifting on every intermediate deletion. A pointer-based Singly Linked List resolves this by allowing O(1) node deletion once the target node is located.</p>
    <ul>
      <li><strong>Node Structure (<code>LLNode</code>):</strong> Each node contains passenger attributes (id, name, age, seatNumber, status, priority, bookedAt) and a next pointer to the subsequent node.</li>
      <li><strong>Insertion (<code>insert</code>):</strong> Traverses to the tail and links the new node in O(1) amortized time.</li>
      <li><strong>Deletion (<code>delete</code>):</strong> Searches for the target passenger using a predicate function, re-links pointers (<code>cur.next = cur.next.next</code>), and decrements the list size without memory shifting.</li>
      <li><strong>Traversal (<code>traverse</code>):</strong> Extracts all confirmed passengers as a linear list for dashboard display in O(N) time.</li>
    </ul>

    <h3>B. LIFO Transaction Undo Stack (<code>Stack.py</code>)</h3>
    <p>Booking offices require the ability to instantly reverse mistake bookings or accidental cancellations. This requires reversing the most recent operation first—strict Last-In-First-Out (LIFO) order.</p>
    <ul>
      <li><strong>Top Pointer:</strong> Points to the most recent <code>StackAction</code> object (action type, description, timestamp, passengerId, trainId, seatNumber).</li>
      <li><strong>Push (<code>push</code>):</strong> Pushes a new transaction onto the stack in O(1) time.</li>
      <li><strong>Pop (<code>pop</code>):</strong> Removes and returns the top transaction in O(1) time. The engine inspects the action type: if 'book', it cancels the ticket; if 'cancel', it re-books the seat; if 'promote', it demotes the passenger back to the waitlist.</li>
    </ul>

    <h3>C. FIFO Chronological Waitlist Queue (<code>Queue.py</code>)</h3>
    <p>When a train reaches its confirmed seating capacity, subsequent booking requests must be held fairly. A First-In-First-Out (FIFO) queue guarantees that passengers who requested tickets first are served first when cancellations occur.</p>
    <ul>
      <li><strong>Front Pointer:</strong> Points to the earliest waitlisted passenger (dequeue point).</li>
      <li><strong>Rear Pointer:</strong> Points to the latest waitlisted passenger (enqueue point).</li>
      <li><strong>Enqueue (<code>enqueue</code>):</strong> Appends an overflow booking to the rear in O(1) time.</li>
      <li><strong>Dequeue (<code>dequeue</code>):</strong> Removes and promotes the earliest waitlisted passenger from the front in O(1) time.</li>
    </ul>

    <h3>D. Shunting-Yard Postfix Calculator (<code>PostfixCalculator.py</code>)</h3>
    <p>Railway tariff formulas combine base fares, distance coefficients, concession slabs, and taxes (e.g., <code>base + distance * rate - discount</code>). Infix notation is inherently ambiguous without parentheses. The system resolves this using Dijkstra's Shunting-Yard algorithm:</p>
    <ul>
      <li><strong>Infix-to-Postfix Conversion:</strong> Converts infix expressions into Reverse Polish Notation (RPN) using an operator stack and operator precedence rules (<code>*</code>, <code>/</code> &gt; <code>+</code>, <code>-</code>).</li>
      <li><strong>Postfix Evaluation:</strong> Scans postfix tokens from left to right: operands are pushed onto an evaluation stack; operators pop two operands, compute the result, and push it back. The final fare is computed in a single clean O(N) pass.</li>
    </ul>

    <div class="figure-container">
      <img src="{img2_b64}" class="figure-img" alt="Phase 1 Visualizer" />
      <div class="figure-caption">Figure 7.1: Live screenshot of Phase 1 showing interactive ticket reservation, confirmed passenger manifest managed via Linked List, FIFO Waitlist Queue, LIFO Undo History Stack, and the stack-based Postfix Fare Calculator.</div>
    </div>

    <h2>7.2. Phase 2: Hierarchical & Network Data Structures (Non-Linear Structures)</h2>
    <p>Phase 2 captures the non-linear realities of railway systems: administrative organizational trees, rapid train indexing, and physical track topology.</p>

    <h3>A. Administrative Binary Tree (<code>BinaryTree.py</code>)</h3>
    <p>Railway governance is organized hierarchically: Railway Zones (e.g., Northern, Western) oversee multiple Divisions, which in turn oversee individual Stations. A flat relational table obscures these natural parent-child relationships. The Binary Tree models this hierarchy:</p>
    <ul>
      <li><strong>Hierarchical Nodes (<code>TreeNode</code>):</strong> Left child represents subdivisions or lexicographically lower entities; right child represents peer or higher entities.</li>
      <li><strong>In-Order Traversal:</strong> Traverses Left -&gt; Root -&gt; Right, extracting an alphabetized directory of administrative entities.</li>
      <li><strong>Level-Order Traversal:</strong> Traverses level-by-level using an auxiliary queue, grouping entities by administrative tier (Zones at Level 0, Divisions at Level 1, Stations at Level 2).</li>
    </ul>

    <h3>B. Train Indexing Binary Search Tree (<code>BinarySearchTree.py</code>)</h3>
    <p>Scanning thousands of train records linearly (O(N)) introduces latency. The Binary Search Tree indexes trains by unique 5-digit train numbers (<code>number</code>). For every node N, all nodes in Left(N) have number &lt; N.number, and all nodes in Right(N) have number &gt; N.number.</p>
    <ul>
      <li><strong>Search with Step Tracking:</strong> Compares target train number with current node; recursively branches left if smaller or right if larger, halving the search space at each step in O(log N) average time. Every comparison is logged for visual tracing.</li>
      <li><strong>Complete 3-Case Node Deletion:</strong> Case 1 (leaf node: set parent pointer to None); Case 2 (single child: link parent directly to child); Case 3 (two children: locate in-order successor—minimum node in right subtree—copy its data, and recursively delete the successor).</li>
    </ul>

    <h3>C. Railway Network Adjacency List Graph (<code>Graph.py</code>)</h3>
    <p>Track routes represent a cyclic, weighted graph where stations are vertices and rail lines are edges with distance (km) and fare (INR). Stored as an Adjacency List <code>Dict[str, List[GraphEdge]]</code>:</p>
    <ul>
      <li><strong>Breadth-First Search (BFS):</strong> Explores station neighbors level-by-level using a FIFO queue and a visited set. Guarantees finding the route with the absolute minimum number of station transfers (hops) in O(V + E) time.</li>
      <li><strong>Depth-First Search (DFS):</strong> Recursively traverses along each track corridor as deep as possible before backtracking. Validates network connectivity and reachability between distant terminal hubs in O(V + E) time.</li>
    </ul>

    <div class="figure-container">
      <img src="{img3_b64}" class="figure-img" alt="Phase 2 Visualizer" />
      <div class="figure-caption">Figure 7.2: Live screenshot of Phase 2 showing the Administrative Binary Tree hierarchy, O(log N) Binary Search Tree train lookup with step tracking, and the Adjacency List Network Graph demonstrating BFS/DFS path traversal.</div>
    </div>

    <h2>7.3. Phase 3: Searching, Sorting & Priority Scheduling (Efficiency & Multi-Tier Queues)</h2>
    <p>Phase 3 provides advanced fleet searching, divide-and-conquer sorting, and priority-based passenger dispatching.</p>

    <h3>A. Searching Algorithms Suite (<code>Searching.py</code>)</h3>
    <ul>
      <li><strong>Linear Search:</strong> Scans train records item-by-item, checking case-insensitive substring matches against train names in O(N) time. Essential for partial name queries on unsorted data.</li>
      <li><strong>Binary Search by Train Number:</strong> Pre-sorts train records in ascending order by train number. Tracks <code>low</code>, <code>mid</code>, and <code>high</code> pointers, discarding half the array each step. Logs comparison results (MATCH, GO_LEFT, GO_RIGHT) with ASCII pointer diagrams.</li>
      <li><strong>Binary Search by Train Name:</strong> Pre-sorts train records alphabetically by name and executes binary search using string comparisons.</li>
    </ul>

    <h3>B. Sorting Algorithms Suite (<code>Sorting.py</code>)</h3>
    <ul>
      <li><strong>Merge Sort (<code>merge_sort</code>):</strong> Pure recursive divide-and-conquer algorithm. Recursively splits array into left and right halves at <code>mid = len(arr) // 2</code> (Divide), then merges sorted halves using two pointers (Conquer). Guaranteed O(N log N) time in best, average, and worst cases. Stable: preserves relative order of equal keys. Records all divide and merge steps for visual rendering.</li>
      <li><strong>Quick Sort (<code>quick_sort</code>):</strong> Partitions elements around a median pivot into left (&lt; pivot), equal (= pivot), and right (&gt; pivot) subarrays. Fast average-case O(N log N) runtime.</li>
      <li><strong>Insertion Sort (<code>insertion_sort</code>):</strong> Incrementally builds sorted prefix. Demonstrates O(N) efficiency on nearly-sorted arrays.</li>
    </ul>

    <h3>C. Binary Min-Heap Priority Queue (<code>MinHeap.py</code>)</h3>
    <p>Railway waitlists are not homogeneous: defense personnel, medical emergencies, and senior citizens require priority over general bookings. The complete Binary Min-Heap priority queue enforces this:</p>
    <ul>
      <li><strong>Array-Backed Complete Tree:</strong> Stored inside a contiguous array where for every index i: Parent = (i-1)//2, Left Child = 2i+1, Right Child = 2i+2. Invariant: Priority(Parent) &le; Priority(Child).</li>
      <li><strong>Sift-Up (<code>heapify_up</code>):</strong> Swaps child with parent while child priority &lt; parent priority, restoring heap order in O(log N) time.</li>
      <li><strong>Sift-Down (<code>heapify_down</code>):</strong> Extracts root (highest priority item), moves last element to root, and sifts down by swapping with smaller child in O(log N) time.</li>
      <li><strong>Priority Tiers:</strong> Priority 1: VIP / Medical Emergency; Priority 2: Senior Citizen / Divyangjan; Priority 3: Defense Personnel; Priority 4: Tatkal / Premium; Priority 5: General Public.</li>
    </ul>

    <div class="figure-container">
      <img src="{img4_b64}" class="figure-img" alt="Phase 3 Visualizer" />
      <div class="figure-caption">Figure 7.3: Live screenshot of Phase 3 showing fleet performance analytics, Linear vs. Binary search comparison, step-by-step Merge Sort divide-and-conquer trace, and the 5-Tier Min-Heap priority waitlist dispatch.</div>
    </div>

    <h2>7.4. Phase 4: Pure Greedy Algorithmic Optimization Suite (CLO2 Optimization Paradigm)</h2>
    <p>Phase 4 addresses core physical resource constraints strictly within the Greedy Algorithm paradigm (CLO2 syllabus competency). All non-greedy concepts—including Dijkstra's shortest path, Dynamic Programming (DP), Backtracking, and seat allocation permutations—are strictly excluded from this phase.</p>

    <h3>A. Theoretical Foundations of the Greedy Paradigm</h3>
    <p>A greedy algorithm builds a solution piece-by-piece, always choosing the next piece that offers the most immediate benefit (greedy-choice property) without reconsidering past decisions. For a greedy approach to yield a globally optimal solution, two conditions must hold:</p>
    <ul>
      <li><strong>1. Greedy-Choice Property:</strong> A globally optimal solution can be arrived at by making locally optimal (greedy) choices at each step.</li>
      <li><strong>2. Optimal Substructure:</strong> An optimal solution to the problem contains within it optimal solutions to sub-problems.</li>
    </ul>

    <h3>B. Module 1: Greedy Activity Selection for Single-Platform Train Scheduling (CLRS 16.1)</h3>
    <p>A major junction terminal operates 1 dedicated high-speed platform track. Given a set of N fleet trains S = {{T1, T2, ..., TN}}, each with arrival time a_i and departure time d_i (a_i &lt; d_i), two trains are compatible if their intervals [a_i, d_i) and [a_j, d_j) do not overlap. Objective: Maximize the number of non-overlapping trains scheduled on this single track.</p>
    <ul>
      <li><strong>Greedy Choice:</strong> Always select the compatible train with the earliest departure (finish) time d_k. This leaves the maximal remaining platform time for subsequent trains.</li>
      <li><strong>Optimality Proof by Substitution:</strong> Let S be ordered by finish time d_1 &le; d_2 &le; ... &le; d_N. Let B be an optimal subset whose first train is T_k. If T_k = T_1, the greedy choice is already in an optimal solution. If T_k &ne; T_1, replace T_k with T_1 to form B' = (B \\ {{T_k}}) U {{T_1}}. Since d_1 &le; d_k &le; a_j for all subsequent trains T_j in B, T_1 cannot conflict with any remaining train. Thus |B'| = |B|, proving B' is also optimal. By induction, the greedy strategy is globally optimal.</li>
      <li><strong>Fleet Trace Results:</strong> Candidate trains considered: 8. Selected: 3 trains (#12007 Gatimaan Express 08:10-&gt;09:50; #12626 Kerala Express 11:25-&gt;17:30; #12909 Maharaja Express 19:30-&gt;22:15). Track utilization achieved: 43.8% of daily operational hours.</li>
    </ul>

    <div class="figure-container">
      <img src="{img5_b64}" class="figure-img" alt="Phase 4 Activity Selection" />
      <div class="figure-caption">Figure 7.4: Live screenshot of Phase 4 Greedy Activity Selection showing the ASCII track timeline, step-by-step decision trace, and the optimal 3-train non-overlapping schedule.</div>
    </div>

    <h3>C. Module 2: Greedy Interval Partitioning for Minimum Platform Allocation</h3>
    <p>To eliminate train holding delays outside signals, station management must assign every arriving train to a platform such that no two trains occupy the same platform concurrently. Objective: Partition N trains into the minimum number of platforms k.</p>
    <ul>
      <li><strong>Greedy Strategy:</strong> 1. Sort all trains by arrival time a_1 &le; a_2 &le; ... &le; a_N. 2. Maintain an array platform_free_at tracking the departure time of each platform's active train. 3. For each arriving train, greedily assign it to the lowest-numbered platform whose active train has already departed. 4. If all active platforms are busy, spawn a new platform k+1.</li>
      <li><strong>Optimality Proof:</strong> Suppose the algorithm allocates d platforms. When platform d was opened for some train T_i, all existing d-1 platforms were occupied by trains whose departure times exceeded a_i. Thus, exactly d trains overlap concurrently at time a_i. No valid schedule can use fewer than d platforms because d trains require separate tracks simultaneously. Hence, d is minimal and globally optimal.</li>
      <li><strong>Allocation Matrix on Fleet:</strong> Platform 1 (2 trains): #12002 Shatabdi (06:00-14:00), #12001 Rajdhani (16:55-20:15). Platform 2 (2 trains): #12608 Brindavan (07:15-13:00), #12951 Duronto (17:25-21:55). Platform 3 (3 trains): #12007 Gatimaan (08:10-09:50), #12626 Kerala (11:25-17:30), #12909 Maharaja (19:30-22:15). Platform 4 (1 train): #12259 Garib Rath (20:00-23:30). Result: Minimum 4 platforms required; 0.0 minutes holding delay.</li>
    </ul>

    <div class="figure-container">
      <img src="{img6_b64}" class="figure-img" alt="Phase 4 Platform Partitioning" />
      <div class="figure-caption">Figure 7.5: Live screenshot of Phase 4 Greedy Interval Partitioning showing the minimum 4-platform assignment matrix and chronological event allocation trace.</div>
    </div>

    <h3>D. Module 3: Greedy Fractional Knapsack for Parcel Van Cargo Payload Yield (CLRS 16.2)</h3>
    <p>High-speed parcel vans attached to express passenger trains have a weight payload limit W = 600 kg. Given M commercial parcel consignments with weight w_i &gt; 0 and commercial value v_i &gt; 0, consignments can be fractionally divided. Objective: Maximize total freight revenue under payload capacity.</p>
    <ul>
      <li><strong>Greedy Choice:</strong> Calculate value density ratio r_i = v_i / w_i (INR/kg). Sort parcels descending by value density. Greedily pack 100% of highest-density parcels, fractionally dividing the boundary parcel to saturate payload to exactly 100.0%.</li>
      <li><strong>Optimality Proof:</strong> Suppose an optimal solution does not pack the highest-density available parcel k to its maximum extent. Then there exists a lower-density parcel j with r_j &lt; r_k. Replacing an amount epsilon of parcel j with parcel k increases total value by epsilon * (r_k - r_j) &gt; 0, contradicting optimality. Hence the greedy choice is globally optimal.</li>
      <li><strong>Optimization Results:</strong> Van capacity: 600.0 kg. Dispatched packages: PKG-08 Cryogenic Samples (50kg, Rs.30,000 [FULL]); PKG-03 Semiconductor Parts (60kg, Rs.32,000 [FULL]); PKG-06 Security Documents (40kg, Rs.15,000 [FULL]); PKG-04 Defense Relays (110kg, Rs.38,000 [FULL]); PKG-01 Life-Saving Vaccines (80kg, Rs.24,000 [FULL]); PKG-02 Perishable Produce (140kg, Rs.18,000 [FULL]); PKG-05 E-Commerce Air Cargo (120kg out of 220kg taken, 54.5%, Rs.14,170 [FRACTION]). Total revenue: INR 171,170.00 at 100% van fill.</li>
    </ul>

    <div class="figure-container">
      <img src="{img7_b64}" class="figure-img" alt="Phase 4 Cargo Knapsack" />
      <div class="figure-caption">Figure 7.6: Live screenshot of Phase 4 Greedy Fractional Knapsack cargo optimizer showing parcels ranked by value density, boundary item fractioning, and 100% vehicle fill.</div>
    </div>
  </div>

  <!-- 8. SOURCE CODE -->
  <div class="page-break">
    <h1>8. SOURCE CODE (FUNCTIONAL CODE STRUCTURE)</h1>
    <p>This chapter provides the complete functional source code structures across all four phases of the Smart Railway Management System, demonstrating clean software architecture and algorithmic purity.</p>

    <h2>8.1. Phase 1 Functional Code Structure</h2>
    <div class="code-caption">LinkedList.py — Generic Passenger Manifest Singly Linked List</div>
    <div class="code-block">{code_ll}</div>

    <div class="code-caption">Stack.py — Generic LIFO Transaction Undo Stack</div>
    <div class="code-block">{code_stk}</div>

    <div class="code-caption">Queue.py — Generic FIFO Chronological Waitlist Queue</div>
    <div class="code-block">{code_q}</div>

    <div class="code-caption">PostfixCalculator.py — Shunting-Yard Infix-to-Postfix & Stack Evaluator</div>
    <div class="code-block">{code_post}</div>

    <div class="code-caption">DiscountCalc.py — Recursive vs. Iterative Concession Slab Analysis</div>
    <div class="code-block">{code_disc}</div>

    <h2>8.2. Phase 2 Functional Code Structure</h2>
    <div class="code-caption">BinaryTree.py — Administrative Zone Hierarchy Binary Tree</div>
    <div class="code-block">{code_bt}</div>

    <div class="code-caption">BinarySearchTree.py — Train Indexing BST with 3-Case Deletion</div>
    <div class="code-block">{code_bst}</div>

    <div class="code-caption">Graph.py — Railway Network Adjacency List Graph with BFS/DFS</div>
    <div class="code-block">{code_grp}</div>

    <h2>8.3. Phase 3 Functional Code Structure</h2>
    <div class="code-caption">Searching.py — Linear Search & Binary Search (Number & Name)</div>
    <div class="code-block">{code_srch}</div>

    <div class="code-caption">Sorting.py — Stable Merge Sort, Quick Sort & Insertion Sort</div>
    <div class="code-block">{code_sort}</div>

    <div class="code-caption">MinHeap.py — 5-Tier Binary Min-Heap Priority Queue</div>
    <div class="code-block">{code_heap}</div>

    <h2>8.4. Phase 4 Functional Code Structure (Pure Greedy Optimization)</h2>
    <div class="code-caption">GreedyScheduler.py — Pure Greedy Optimization Suite (Activity Selection, Interval Partitioning, Fractional Knapsack)</div>
    <div class="code-block">{code_greedy}</div>
  </div>

  <!-- 9. FEATURES -->
  <div class="page-break">
    <h1>9. FEATURES OF THE PROJECT</h1>
    <ul>
      <li><strong>1. Constant-Time Dynamic Reservations:</strong> Enables sub-millisecond passenger manifest booking and cancellations via pointer-relinking without contiguous array element-shifting overhead.</li>
      <li><strong>2. Auditable Single-Click Undo System:</strong> Guarantees reversible auditability for counter operators by recording bookings, cancellations, and promotions on a strict LIFO stack.</li>
      <li><strong>3. Stack-Based Dynamic Fare Engine:</strong> Resolves dynamic multi-term tariff formulas without mathematical ambiguity using Shunting-Yard infix-to-postfix parsing and stack evaluation.</li>
      <li><strong>4. Logarithmic Train Directory Lookup:</strong> Indexes 5-digit train numbers in a Binary Search Tree, reducing average search complexity from linear O(N) to logarithmic O(log N).</li>
      <li><strong>5. Network Graph Connectivity Analysis:</strong> Accurately determines minimum-transfer train routes using Breadth-First Search (BFS) and deep corridor reachability using Depth-First Search (DFS).</li>
      <li><strong>6. Multi-Criteria Fleet Sorting Suite:</strong> Provides stable divide-and-conquer Merge Sort with interactive step-by-step tree visualization, alongside Quick Sort and Insertion Sort.</li>
      <li><strong>7. Empirical Micro-Benchmarking:</strong> Measures real-time algorithm execution times in microseconds (&mu;s), enabling empirical verification of theoretical big-O complexities.</li>
      <li><strong>8. Multi-Tier Urgency Priority Dispatch:</strong> Dispatches waitlisted passengers according to human urgency (Medical/VIP, Senior Citizen, Defense, Tatkal, General) using an array-backed Binary Min-Heap.</li>
      <li><strong>9. Single-Track Throughput Optimization:</strong> Maximizes train throughput on high-speed single tracks using CLRS 16.1 Greedy Activity Selection.</li>
      <li><strong>10. Collision-Free Station Platform Sizing:</strong> Calculates the exact minimum platform count required at terminal junctions to guarantee zero train holding delays.</li>
      <li><strong>11. Express Freight Yield Maximization:</strong> Maximizes parcel van freight revenue yield (INR/kg) at 100% capacity fill using CLRS 16.2 Greedy Fractional Knapsack.</li>
      <li><strong>12. Dual Terminal & Visualizer Modes:</strong> Operates both as standalone terminal Python suites with ASCII diagrams and as an interactive Flask web dashboard with live theme switching.</li>
    </ul>
  </div>

  <!-- 10. FUTURE ENHANCEMENTS -->
  <div class="page-break">
    <h1>10. FUTURE ENHANCEMENTS</h1>
    <ul>
      <li><strong>1. Self-Balancing Tree Indexing (AVL / Red-Black):</strong> Upgrade the standard Binary Search Tree to a self-balancing AVL or Red-Black Tree. This guarantees worst-case O(log N) lookup, insertion, and deletion times even under strictly sequential train number insertions, eliminating tree skew.</li>
      <li><strong>2. Hybrid In-Memory & Relational Persistence:</strong> Incorporate an asynchronous persistence layer combining Redis (for in-memory heap/queue state) with PostgreSQL (for historical audit logs), ensuring full ACID transaction durability across system reboots.</li>
      <li><strong>3. Dynamic Real-Time Delay Rescheduling:</strong> Extend the Greedy Interval Partitioning engine to dynamically adjust platform assignments in real time when incoming trains report transit delays, providing autonomous decision support to station masters.</li>
      <li><strong>4. IoT Track Telemetry Simulator:</strong> Connect the Graph topology engine to simulated GPS telemetry feeds over MQTT, dynamically updating edge weights (travel times) in response to weather or maintenance track blocks.</li>
      <li><strong>5. Multi-Station Yard Network Optimization:</strong> Expand platform allocation from isolated terminal stations to network-wide junction dispatching across adjacent terminal stations.</li>
    </ul>
  </div>

  <!-- 11. CONCLUSION -->
  <div class="page-break">
    <h1>11. CONCLUSION</h1>
    <p>The Smart Railway Management System (SRMS) proves that foundational principles of Data Structures and Algorithms provide superior efficiency, determinism, and scalability when addressing the complex logistical demands of the railway industry. By intentionally replacing generic black-box database queries with custom, specialized in-memory data structures, SRMS demonstrates marked operational advantages across all four phases:</p>
    <ul>
      <li><strong>Linear Foundation:</strong> Phase 1 established linear data integrity, demonstrating O(1) manifest updates via Singly Linked Lists, auditable transaction rollbacks via LIFO Stacks, equitable waitlists via FIFO Queues, and robust formula parsing via Shunting-Yard Postfix evaluation.</li>
      <li><strong>Hierarchical & Network Reality:</strong> Phase 2 captured real-world organizational and physical realities, mirroring administrative divisions via Binary Trees, accelerating train number searches to O(log N) via Binary Search Trees, and validating track connectivity via Adjacency List Graphs with BFS and DFS traversals.</li>
      <li><strong>Search, Sort & Priority Execution:</strong> Phase 3 optimized operational efficiency, pairing Linear and Binary Search with Stable Merge Sort divide-and-conquer tracing, while ensuring humane, urgency-aware waitlist dispatching through a 5-tier Binary Min-Heap Priority Queue.</li>
      <li><strong>Pure Greedy Optimization (CLO2):</strong> Phase 4 resolved physical resource constraints strictly within the Greedy Algorithm paradigm (CLO2), mathematically demonstrating that earliest-departure Activity Selection maximizes track throughput, chronological Interval Partitioning eliminates train holding delays with minimum platform construction, and value-density Fractional Knapsack packing maximizes freight revenue yield.</li>
    </ul>
    <p>Accompanied by rigorous mathematical proofs, comprehensive asymptotic complexity analyses, 100% verified terminal test suites, and an interactive Flask web visualizer, SRMS serves as an exemplary, production-grade technical project report and algorithmic blueprint for modern transportation informatics.</p>
  </div>

</body>
</html>
"""

with open(output_html, "w", encoding="utf-8") as f:
    f.write(html_content)
print(f"Generated Print-Ready HTML Document: {output_html}")

with open(art_html, "w", encoding="utf-8") as f:
    f.write(html_content)
print(f"Copied to Artifacts: {art_html}")
