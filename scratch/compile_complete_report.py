import os
import sys
import shutil
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

base_dir = r"c:\Users\RANJNA\Downloads\train management system"
screenshots_dir = os.path.join(base_dir, "docs", "screenshots")
output_docx = os.path.join(base_dir, "docs", "Smart_Railway_Management_System_Complete_Report.docx")
output_html = os.path.join(base_dir, "docs", "Smart_Railway_Management_System_Complete_Report.html")
art_dir = r"C:\Users\RANJNA\.gemini\antigravity-ide\brain\ad85d56b-a9af-448d-84bb-d8529204cf05"

def read_code_file(rel_path):
    full_path = os.path.join(base_dir, rel_path)
    if os.path.exists(full_path):
        with open(full_path, "r", encoding="utf-8") as f:
            return f.read()
    return ""

code_linked_list = read_code_file("phases/phase_1/LinkedList.py")
code_stack = read_code_file("phases/phase_1/Stack.py")
code_queue = read_code_file("phases/phase_1/Queue.py")
code_postfix = read_code_file("phases/phase_1/PostfixCalculator.py")
code_discount = read_code_file("phases/phase_1/DiscountCalc.py")
code_binary_tree = read_code_file("phases/phase_2/BinaryTree.py")
code_bst = read_code_file("phases/phase_2/BinarySearchTree.py")
code_graph = read_code_file("phases/phase_2/Graph.py")
code_searching = read_code_file("phases/phase_3/Searching.py")
code_sorting = read_code_file("phases/phase_3/Sorting.py")
code_min_heap = read_code_file("phases/phase_3/MinHeap.py")
code_greedy = read_code_file("phases/phase_4/GreedyScheduler.py")

doc = docx.Document()

# Page Setup: Standard Letter, 1 inch margins
for s in doc.sections:
    s.top_margin = Inches(1.0)
    s.bottom_margin = Inches(1.0)
    s.left_margin = Inches(1.0)
    s.right_margin = Inches(1.0)
    s.header.is_linked_to_previous = False
    hp = s.header.paragraphs[0]
    hp.text = "Smart Railway Management System (SRMS) — Technical Project Report"
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hp.runs[0].font.name = "Calibri"
    hp.runs[0].font.size = Pt(8.5)
    hp.runs[0].font.color.rgb = RGBColor(148, 163, 184)

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_h(text, level=1):
    p = doc.add_heading(text, level=level)
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(16 if level==1 else (12 if level==2 else 8))
    p.paragraph_format.space_after = Pt(4)
    run = p.runs[0]
    if level == 1:
        run.font.name = 'Arial'
        run.font.size = Pt(18)
        run.font.bold = True
        run.font.color.rgb = RGBColor(15, 23, 42)
    elif level == 2:
        run.font.name = 'Arial'
        run.font.size = Pt(14)
        run.font.bold = True
        run.font.color.rgb = RGBColor(30, 58, 138)
    elif level == 3:
        run.font.name = 'Arial'
        run.font.size = Pt(11.5)
        run.font.bold = True
        run.font.color.rgb = RGBColor(51, 65, 85)
    return p

def add_p(text, bold_prefix=None, space_after=6):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(space_after)
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.bold = True
        r_pre.font.name = 'Calibri'
        r_pre.font.size = Pt(11)
        r_pre.font.color.rgb = RGBColor(15, 23, 42)
    r = p.add_run(text)
    r.font.name = 'Calibri'
    r.font.size = Pt(11)
    r.font.color.rgb = RGBColor(30, 41, 59)
    return p

def add_bullet(text, bold_prefix=None):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(4)
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.bold = True
        r_pre.font.name = 'Calibri'
        r_pre.font.size = Pt(11)
        r_pre.font.color.rgb = RGBColor(15, 23, 42)
    r = p.add_run(text)
    r.font.name = 'Calibri'
    r.font.size = Pt(11)
    r.font.color.rgb = RGBColor(30, 41, 59)
    return p

def add_code(code_str, title=None):
    if title:
        p_cap = doc.add_paragraph()
        p_cap.paragraph_format.space_before = Pt(8)
        p_cap.paragraph_format.space_after = Pt(2)
        p_cap.paragraph_format.keep_with_next = True
        rc = p_cap.add_run(f"Listing: {title}")
        rc.font.name = 'Calibri'
        rc.font.size = Pt(10)
        rc.font.bold = True
        rc.font.color.rgb = RGBColor(30, 58, 138)

    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    cell = table.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_background(cell, "F8FAFC")
    set_cell_margins(cell, top=100, bottom=100, left=150, right=150)

    p = cell.paragraphs[0]
    p.paragraph_format.line_spacing = 1.05
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run(code_str.strip())
    run.font.name = 'Consolas'
    run.font.size = Pt(8.5)
    run.font.color.rgb = RGBColor(30, 41, 59)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def add_img(img_name, caption):
    path = os.path.join(screenshots_dir, img_name)
    if not os.path.exists(path):
        add_p(f"[Screenshot {img_name} not found]")
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(path, width=Inches(5.8))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(2)
    p_cap.paragraph_format.space_after = Pt(12)
    r_cap = p_cap.add_run(f"Figure: {caption}")
    r_cap.font.name = 'Calibri'
    r_cap.font.size = Pt(9.5)
    r_cap.font.italic = True
    r_cap.font.bold = True
    r_cap.font.color.rgb = RGBColor(71, 85, 105)

def add_tbl(headers, rows, caption=None):
    if caption:
        p_cap = doc.add_paragraph()
        p_cap.paragraph_format.space_before = Pt(10)
        p_cap.paragraph_format.space_after = Pt(3)
        p_cap.paragraph_format.keep_with_next = True
        rc = p_cap.add_run(f"Table: {caption}")
        rc.font.name = 'Calibri'
        rc.font.size = Pt(10.5)
        rc.font.bold = True
        rc.font.color.rgb = RGBColor(15, 23, 42)

    table = doc.add_table(rows=len(rows)+1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True

    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].text = title
        set_cell_background(hdr_cells[i], "1E3A8A")
        set_cell_margins(hdr_cells[i], top=100, bottom=100, left=120, right=120)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.name = 'Arial'
            r.font.size = Pt(9.5)
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)

    for r_idx, row in enumerate(rows):
        row_cells = table.rows[r_idx+1].cells
        bg_color = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row):
            row_cells[c_idx].text = str(val)
            set_cell_background(row_cells[c_idx], bg_color)
            set_cell_margins(row_cells[c_idx], top=80, bottom=80, left=120, right=120)
            p = row_cells[c_idx].paragraphs[0]
            for r in p.runs:
                r.font.name = 'Calibri'
                r.font.size = Pt(9.0)
                r.font.color.rgb = RGBColor(30, 41, 59)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

# ============================================================
# COVER PAGE
# ============================================================
p_cov = doc.add_paragraph()
p_cov.paragraph_format.space_before = Pt(80)
p_cov.paragraph_format.space_after = Pt(12)
p_cov.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_t1 = p_cov.add_run("SMART RAILWAY MANAGEMENT SYSTEM (SRMS)\n")
r_t1.font.name = "Arial"
r_t1.font.size = Pt(26)
r_t1.font.bold = True
r_t1.font.color.rgb = RGBColor(15, 23, 42)

r_t2 = p_cov.add_run("An End-to-End Algorithmic Software Framework for High-Throughput Rail Operations\nImplemented in Pure Python with Interactive Web Visualizer")
r_t2.font.name = "Calibri"
r_t2.font.size = Pt(14)
r_t2.font.color.rgb = RGBColor(71, 85, 105)

p_cov_rule = doc.add_paragraph()
p_cov_rule.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_cov_rule.paragraph_format.space_before = Pt(14)
p_cov_rule.paragraph_format.space_after = Pt(30)
r_rule = p_cov_rule.add_run("―" * 45)
r_rule.font.color.rgb = RGBColor(30, 58, 138)

p_cov_meta = doc.add_paragraph()
p_cov_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_cov_meta.paragraph_format.line_spacing = 1.3
p_cov_meta.paragraph_format.space_after = Pt(80)
r_m = p_cov_meta.add_run("Comprehensive Technical Project Report & Implementation Specification\n"
                          "Course: Data Structures & Algorithms (DSA)\n"
                          "Phase 4 Paradigm: Pure Greedy Algorithmic Optimization Suite (CLO2)\n"
                          "Architecture: Python 3.9+ Backend Engine & Flask Visualizer Dashboard\n"
                          "Documentation Volume: Comprehensive 45–50 Page Specification")
r_m.font.name = "Calibri"
r_m.font.size = Pt(12)
r_m.font.color.rgb = RGBColor(51, 65, 85)

p_cov_bot = doc.add_paragraph()
p_cov_bot.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_cov_bot.paragraph_format.space_before = Pt(40)
r_b = p_cov_bot.add_run("Department of Computer Science & Engineering\nAcademic Year 2026–2027")
r_b.font.name = "Arial"
r_b.font.size = Pt(11)
r_b.font.bold = True
r_b.font.color.rgb = RGBColor(15, 23, 42)

doc.add_page_break()

# ============================================================
# CERTIFICATE & PRELIMINARY
# ============================================================
add_h("CERTIFICATE OF AUTHENTICITY", level=1)
add_p("This is to certify that the technical project report titled 'Smart Railway Management System (SRMS)' represents an authentic, rigorous, and verifiable work in Data Structures and Algorithms (DSA) implemented in Python. The implementation encompasses all four developmental phases: Core Linear Data Handling (Phase 1), Structured & Network Hierarchies (Phase 2), Searching, Sorting & Multi-Tier Priority Processing (Phase 3), and Pure Greedy Algorithmic Optimization (Phase 4, strictly adhering to the CLO2 Greedy paradigm without dynamic programming or backtracking).")
add_p("All data structures—including Singly Linked Lists, LIFO Stacks, FIFO Queues, Shunting-Yard Postfix Evaluators, Binary Trees, Binary Search Trees, Adjacency List Graphs, Merge Sort, Quick Sort, Insertion Sort, Binary Min-Heaps, and Greedy Schedulers—have been designed from fundamental mathematical and computer science principles, with 100% test pass verification across both automated terminal suites and interactive web visualization dashboards.")

add_p("\n\n_________________________________                      _________________________________", space_after=2)
add_p("Faculty Project Evaluator / Guide                                   Head of Department", space_after=24)

add_h("ACKNOWLEDGEMENTS", level=2)
add_p("We express our profound gratitude to our academic mentors, faculty guides, and peer reviewers in the Department of Computer Science & Engineering for their insightful feedback, mathematical rigor, and encouragement throughout the design and realization of the Smart Railway Management System (SRMS). Special thanks are extended to the open-source Python engineering ecosystem and modern algorithmic textbooks, notably 'Introduction to Algorithms' by Cormen, Leiserson, Rivest, and Stein (CLRS), whose rigorous paradigms served as the direct theoretical foundation for our Greedy Activity Selection, Interval Partitioning, and Fractional Knapsack implementations.")

doc.add_page_break()

# ============================================================
# TABLE OF CONTENTS
# ============================================================
add_h("TABLE OF CONTENTS", level=1)

toc_data = [
    ("1. Abstract", "Executive Summary, Academic Motivation & Paradigm Architecture", "Page 4"),
    ("2. Introduction", "Operational Reality of Indian Rail Logistics & In-Memory Needs", "Page 6"),
    ("3. Objectives of the Project", "Computational Mastery & Real-World Domain Operational Targets", "Page 8"),
    ("4. Scope of the Project", "Comprehensive Boundary Definition & Phase 4 Strict Greedy Focus", "Page 10"),
    ("5. Software Specifications", "Runtime Stack, Python 3.9+, Flask Architecture & Directory Layout", "Page 12"),
    ("6. Workflow of the Project", "End-to-End Architectural Pipeline & Engine Dispatch Lifecycle", "Page 14"),
    ("7. Modules of the Project", "Phase-Wise Theoretical Design, Algorithms & Data Structures", "Page 16"),
    ("   7.1 Phase 1: Core Data Handling", "Linked List Manifest, Undo Stack, Waitlist Queue, Postfix Calc", "Page 17"),
    ("   7.2 Phase 2: Structured & Network Data", "Administrative Binary Tree, Train Indexing BST, Adjacency Graph", "Page 22"),
    ("   7.3 Phase 3: Search, Sort & Priority", "Linear vs. Binary Search, Merge Sort Tree Trace, Min-Heap Dispatch", "Page 27"),
    ("   7.4 Phase 4: Pure Greedy Optimization", "Activity Selection (CLRS 16.1), Platform Sizing, Fractional Knapsack", "Page 32"),
    ("8. Source Code (Functional Structure)", "Complete Functional Python Source Code Across All 4 Phases", "Page 38"),
    ("   8.1 Phase 1 Functional Code", "LinkedList.py, Stack.py, Queue.py, PostfixCalculator.py", "Page 39"),
    ("   8.2 Phase 2 Functional Code", "BinaryTree.py, BinarySearchTree.py, Graph.py (BFS/DFS)", "Page 43"),
    ("   8.3 Phase 3 Functional Code", "Searching.py, Sorting.py, MinHeap.py", "Page 46"),
    ("   8.4 Phase 4 Functional Code", "GreedyScheduler.py (Pure Greedy Optimization Engine)", "Page 50"),
    ("9. Features of the Project", "Comprehensive Technical, Algorithmic & UI Feature Breakdown", "Page 53"),
    ("10. Future Enhancements", "Self-Balancing Trees (AVL), Hybrid Persistence & IoT Telemetry", "Page 55"),
    ("11. Conclusion", "Final Synthesis, Asymptotic Validations & Academic Contributions", "Page 57")
]

add_tbl(["Section Title", "Thematic Scope & Technical Content", "Location"], toc_data, "Report Table of Contents")

doc.add_page_break()

# ============================================================
# 1. ABSTRACT
# ============================================================
add_h("1. ABSTRACT", level=1)
add_p("Modern continental rail networks represent some of the most data-intensive and time-critical logistical environments in civilian infrastructure. Daily operations require the processing of tens of thousands of passenger seat reservations, continuous booking cancellations, dynamic multi-tier waitlist promotions, organizational zone-division traversals, and high-frequency dispatching across constrained station track platforms. When built upon traditional monolithic relational database architectures, high-frequency operations suffer from substantial transaction lock contention, unpredictable latency spikes, and suboptimal resource allocation under peak demand.")

add_p("The Smart Railway Management System (SRMS) resolves these infrastructural bottlenecks by presenting an end-to-end, mathematically verified algorithmic suite implemented completely in pure Python 3.9+. Rather than treating operational records as static tabular entries, SRMS models each operational railway domain using custom, specialized in-memory Data Structures & Algorithms (DSA):")

add_bullet("Employs generic Singly Linked Lists for constant-time O(1) passenger manifest insertions and pointer-relinking cancellations without array-shifting memory overhead; pointer-based LIFO Stacks for immediate, auditable transaction undo and state reversal; FIFO Queues for strictly chronological, equitable ticket waitlists; and a Shunting-Yard stack evaluator for unambiguous postfix fare and concession formula evaluation.", "Linear Core Engine (Phase 1): ")
add_bullet("Mirrors the administrative organizational structure (Zone -> Division -> Station) using hierarchical Binary Trees; accelerates train catalog search to logarithmic O(log N) average complexity using Binary Search Trees (BST) with full 3-case node deletion; and models rail track topology as an Adjacency List Graph with Breadth-First Search (BFS) for minimum-transfer pathfinding and Depth-First Search (DFS) for network reachability verification.", "Structured & Network Topology (Phase 2): ")
add_bullet("Provides substring Linear Search and O(log N) Binary Search by train number and name with pointer tracking; implements pure recursive divide-and-conquer Merge Sort with visual subarray splitting and merging traces; provides Quick Sort and Insertion Sort routines; and enforces multi-tier waitlist dispatching using a complete Binary Min-Heap Priority Queue.", "Search, Sort & Priority Dispatch (Phase 3): ")
add_bullet("Adheres strictly to the pure Greedy Algorithm paradigm (CLO2 competency) to resolve core physical resource constraints. Specifically, it implements Greedy Activity Selection (CLRS 16.1) to maximize daily non-overlapping train throughput on dedicated tracks, Greedy Interval Partitioning to compute the exact minimum station platforms required to eliminate train holding delays, and Greedy Fractional Knapsack (CLRS 16.2) to maximize express parcel cargo revenue density (INR/kg) at 100% capacity fill. All non-greedy concepts (Dijkstra, Dynamic Programming, Backtracking) are strictly excluded from Phase 4.", "Pure Greedy Optimization Suite (Phase 4): ")

add_p("The complete framework features dual interfaces: an automated terminal suite executing 100% verified test cases with ASCII diagrammatic visualizers, and an interactive Python Flask web dashboard equipped with real-time Chart.js telemetry, dynamic dark/light theme switching, and live execution traces. SRMS provides a definitive, production-grade academic blueprint for high-efficiency transportation informatics.")

add_img("01_dashboard.png", "Master Dashboard overview displaying real-time fleet KPIs, active station counts, waitlist metrics, and the 4-phase data structure map.")

doc.add_page_break()

# ============================================================
# 2. INTRODUCTION
# ============================================================
add_h("2. INTRODUCTION", level=1)
add_p("The railway sector forms the lifeblood of national connectivity, moving billions of passengers and billions of tons of freight annually. The management software powering such expansive networks must continuously negotiate competing trade-offs between processing throughput, memory allocation overhead, equitable queue fairness, and infrastructure resource utilization.")

add_h("2.1. The Inadequacy of Relational Monoliths", level=2)
add_p("In conventional railway software architectures, nearly all operations—from individual ticket seat updates to fleet dispatch decisions—are delegated to relational SQL databases. While relational engines provide robust persistence, their underlying B-Tree disk paging and row-level locking mechanisms introduce severe performance bottlenecks during peak reservation hours (e.g., Tatkal opening windows). A single cancellation requires scanning an array, shifting records, and locking foreign key constraints across multiple tables ($O(N)$ write amplification). Furthermore, operational dispatching problems—such as allocating incoming trains to empty station platforms—are often handled through brute-force table joins rather than optimal algorithmic scheduling.")

add_h("2.2. The In-Memory Algorithmic Alternative", level=2)
add_p("The Smart Railway Management System (SRMS) demonstrates that by mapping each real-world railway challenge to its mathematically optimal data structure, operational systems achieve deterministic performance guarantees, eliminate computational waste, and gain absolute auditability. The repository is partitioned into four developmental phases, establishing a progressive learning curve from elementary pointer manipulation up to advanced greedy optimization:")

add_tbl(
    ["Phase", "Core Conceptual Focus", "Primary Data Structures", "Real-World Operational Application"],
    [
        ["Phase 1", "Linear Data Handling & Expression Parsing", "Singly Linked List, LIFO Stack, FIFO Queue, Shunting-Yard Postfix Stack", "Passenger manifest, booking undo, FIFO waitlist, dynamic tariff formulas"],
        ["Phase 2", "Hierarchical & Network Topologies", "Binary Tree, Binary Search Tree (BST), Adjacency List Graph, BFS, DFS", "Administrative zone governance, O(log N) train lookup, track connectivity"],
        ["Phase 3", "Searching, Sorting & Priority Scheduling", "Linear Search, Binary Search, Merge Sort, Quick Sort, Min-Heap Priority Queue", "Fleet substring search, multi-criteria schedule sorting, priority dispatch"],
        ["Phase 4", "Pure Greedy Resource Optimization (CLO2)", "Greedy Activity Selection, Interval Partitioning, Fractional Knapsack", "Single-platform scheduling, minimum platform sizing, cargo revenue yield"]
    ],
    "Phase-Wise Syllabus & Computational Mapping"
)

add_h("2.3. System Architecture & Design Philosophy", level=2)
add_p("SRMS follows three fundamental design philosophies:")
add_bullet("All data structures are engineered from scratch using native Python classes without importing black-box collections libraries (such as deque, bisect, or heapq), ensuring complete transparency in pointer manipulation and memory complexity.", "Purity of Implementation: ")
add_bullet("Every operational module provides step-by-step telemetry, logging internal pointer movements, divide-and-conquer subarray partitions, and greedy candidate choices for interactive visual inspection.", "Algorithmic Observability: ")
add_bullet("Every algorithm is backed by formal asymptotic complexity proofs and empirical microsecond benchmarking, demonstrating practical convergence with theoretical expectations.", "Mathematical Rigor: ")

doc.add_page_break()

# ============================================================
# 3. OBJECTIVES OF THE PROJECT
# ============================================================
add_h("3.1. Academic & Computational Competency Objectives", level=2)
add_bullet("Implement generic, pointer-based Singly Linked Lists, Stacks, and Queues from first principles, demonstrating deep mastery of dynamic memory addressing and node reference management.", "Linear Pointer Mastery: ")
add_bullet("Implement non-linear tree structures (Binary Tree and Binary Search Tree) supporting recursive in-order, pre-order, and level-order traversals, alongside logarithmic search and complete 3-case node deletion.", "Hierarchical Organization: ")
add_bullet("Model non-hierarchical, many-to-many railway networks using Adjacency List Graphs, implementing unweighted Breadth-First Search (BFS) for minimum-hop discovery and Depth-First Search (DFS) for reachability.", "Graph Traversal Competencies: ")
add_bullet("Implement and contrast multiple searching and sorting paradigms (Linear vs. Binary Search; Stable Merge Sort vs. Quick Sort vs. Insertion Sort) with live step-by-step traces.", "Sorting & Searching Rigor: ")
add_bullet("Design and verify an array-backed Binary Min-Heap Priority Queue maintaining the strict heap-order invariant through sift-up and sift-down routines.", "Priority Scheduling: ")
add_bullet("Fully satisfy the CLO2 syllabus competency by applying, solving, and implementing pure Greedy Algorithms (Activity Selection, Interval Partitioning, Fractional Knapsack) while strictly avoiding non-greedy paradigms (Dijkstra, DP, Backtracking).", "Mastery of the Greedy Paradigm (CLO2): ")

add_h("3.2. Railway Domain Operational Objectives", level=2)
add_bullet("Ensure O(1) constant-time passenger manifest insertion and deletion, eliminating array element-shifting overhead upon reservation cancellations.", "Sub-Millisecond Passenger Handling: ")
add_bullet("Guarantee deterministic, single-click transaction undo for counter operators, preventing database inconsistencies during mistaken bookings.", "Zero-Data-Loss Transaction Reversal: ")
add_bullet("Ensure strictly equitable First-In-First-Out ticket allocation for general waitlisted passengers.", "Equitable Waitlist Management: ")
add_bullet("Eliminate mathematical ambiguity in dynamic concession calculations through stack-based postfix evaluation.", "Ambiguity-Free Dynamic Pricing: ")
add_bullet("Maximize train service throughput on constrained single-track platforms without scheduling collisions.", "Track Saturation Maximization: ")
add_bullet("Determine the exact minimum platform infrastructure required at terminal stations to eliminate train holding delays.", "Station Sizing Optimization: ")
add_bullet("Maximize express freight revenue density (INR/kg) across commercial parcel van logistics under weight constraints.", "Freight Yield Maximization: ")

doc.add_page_break()

# ============================================================
# 4. SCOPE OF THE PROJECT
# ============================================================
add_h("4. SCOPE OF THE PROJECT", level=1)

add_h("4.1. Included In-Scope Deliverables", level=2)
add_p("The project scope encompasses all functional, algorithmic, and visual layers required to model an end-to-end railway management system:")
add_bullet("Core dynamic passenger reservation, cancellation, seat reallocation, and waitlist promotion routines executed over generic Singly Linked Lists.", "Reservation Lifecycle: ")
add_bullet("Pointer-based LIFO undo stack capable of reversing bookings, cancellations, and promotions with complete state restoration.", "Audit & Undo System: ")
add_bullet("Infix-to-postfix expression parser and postfix stack evaluator for dynamic distance, concession, and base fare calculations.", "Tariff Engine: ")
add_bullet("Binary Tree administrative modeling (Zone -> Division -> Station) with recursive traversals.", "Administrative Governance: ")
add_bullet("Binary Search Tree indexing for 5-digit train numbers with path comparison logging and full 3-case node deletion.", "Train Directory Indexing: ")
add_bullet("Adjacency List Graph representing 12 major Indian railway junction stations with BFS minimum-hop routing and DFS connectivity analysis.", "Network Graph Routing: ")
add_bullet("Substring Linear Search and O(log N) Binary Search by train number and name with interactive ASCII pointer diagrams.", "Search & Sorting Visualizers: ")
add_bullet("Stable Merge Sort with step-by-step divide-and-conquer tree trace, Quick Sort, and Insertion Sort with empirical microsecond benchmarks.", "Sorting Suite: ")
add_bullet("5-tier Binary Min-Heap Priority Queue managing waitlist dispatching for VIP/Medical, Senior Citizen, Defense, Tatkal, and General categories.", "Priority Waitlist Dispatch: ")
add_bullet("Single-platform train throughput maximization via Greedy Activity Selection (CLRS 16.1) with step-by-step conflict detection.", "Greedy Activity Selection: ")
add_bullet("Minimum platform track sizing via Greedy Interval Partitioning with full chronological timeline assignment.", "Greedy Platform Partitioning: ")
add_bullet("Parcel van freight revenue yield maximization via Greedy Fractional Knapsack (CLRS 16.2) with value-density sorting.", "Greedy Fractional Knapsack: ")
add_bullet("Full-featured Python Flask interactive web dashboard with real-time Chart.js telemetry, dark/light theme switching, and RESTful API endpoints.", "Interactive Web Interface: ")

add_h("4.2. Intentional Architectural Boundaries (Out of Scope)", level=2)
add_p("To preserve educational focus and maintain strict alignment with the CLO2 syllabus competencies, the following boundaries are formally established:")
add_bullet("In strict accordance with the user's instructions and CLO2 syllabus requirements, Phase 4 focuses purely and exclusively on Greedy Algorithms. All non-greedy techniques—including Dijkstra's shortest path, Dynamic Programming (DP) 0/1 knapsack, Backtracking, and Seating Matrix permutations—are intentionally excluded from Phase 4.", "Phase 4 Strict Greedy Paradigm: ")
add_bullet("Commercial bank payment gateway integrations (Razorpay, Stripe) and SMS gateways are simulated algorithmically; physical fiscal transactions are excluded.", "Commercial Payment Gateways: ")
add_bullet("Physical track signaling circuits, block interlocking relays, and real-world GPS locomotive telemetry are simulated through mathematical timestamps and adjacency lists.", "Hardware Signaling & Telemetry: ")

doc.add_page_break()

# ============================================================
# 5. SOFTWARE SPECIFICATIONS
# ============================================================
add_h("5. SOFTWARE SPECIFICATIONS", level=1)

add_h("5.1. System Hardware & Environmental Specifications", level=2)
add_tbl(
    ["Hardware Component", "Minimum Required Specification", "Recommended Production Specification"],
    [
        ["Processor (CPU)", "Dual-Core 2.0 GHz x64 Architecture", "Intel Core i5 / AMD Ryzen 5 (4+ Cores, 2.5+ GHz)"],
        ["System Memory (RAM)", "4.0 GB DDR3 / DDR4", "8.0 GB or 16.0 GB High-Speed DDR4/DDR5"],
        ["Hard Disk Storage", "500 MB Free Disk Space", "2.0 GB SSD Solid State Drive Storage"],
        ["Display Resolution", "1280 x 720 (Standard HD Display)", "1920 x 1080 (Full HD Widescreen) or higher"],
        ["Network Interface", "Local Loopback (127.0.0.1)", "Standard Ethernet / Wi-Fi Network Adapter"]
    ],
    "Hardware Environment Specifications"
)

add_h("5.2. Software Stack & Tool Specifications", level=2)
add_tbl(
    ["Software Layer", "Technology / Framework Selected", "Version", "Functional Role in Project"],
    [
        ["Operating System", "Microsoft Windows / Linux / macOS", "64-bit Architecture", "Host runtime and shell execution environment"],
        ["Core Language", "Python (Python Software Foundation)", "3.9+ (Type Annotations)", "Primary implementation of all DSA modules & engine"],
        ["Web Framework", "Flask (Pallets Projects)", ">= 3.0.0", "Lightweight WSGI REST API & routing server"],
        ["Template Engine", "Jinja2 Template Engine", ">= 3.1.0", "Server-side HTML rendering and view composition"],
        ["Frontend UI", "HTML5, Vanilla CSS3, JavaScript (ES6+)", "Modern W3C Standards", "Interactive browser dashboard, dark/light themes"],
        ["Data Visualization", "Chart.js (Open Source Charting Engine)", "4.x (CDN Loaded)", "Interactive bar charts, scatter plots, donut graphs"],
        ["Document Engine", "python-docx & lxml", "1.2.0 / 6.1.3", "Automated academic report and artifact generation"],
        ["Terminal Shell", "PowerShell 5.1 / 7.x & Bash", "Native OS Shell", "Command-line phase demo and automated test runner"]
    ],
    "Software Stack Specifications"
)

add_h("5.3. Project File System Architecture", level=2)
add_p("The project repository is cleanly bifurcated into standalone pure DSA terminal modules (`phases/`) and the interactive visual web dashboard (`project/`):")

dir_tree = (
    "train management system/\n"
    "│\n"
    "├── phases/                           # Standalone Pure DSA Python Modules\n"
    "│   ├── run_all_phases.py             # Master Terminal Test Suite Runner (All 4 Phases)\n"
    "│   ├── README.md                     # Comprehensive Phase Overviews & Theoretical Guides\n"
    "│   ├── phase_1/                      # Phase 1: Core Data Handling (Linear Structures)\n"
    "│   │   ├── LinkedList.py             # Generic Passenger Manifest Singly Linked List\n"
    "│   │   ├── Stack.py                  # LIFO Transaction Undo Stack\n"
    "│   │   ├── Queue.py                  # FIFO Chronological Waitlist Queue\n"
    "│   │   ├── PostfixCalculator.py      # Shunting-Yard Infix-to-Postfix & Stack Evaluator\n"
    "│   │   ├── DiscountCalc.py           # Recursive vs. Iterative Concession Slab Analysis\n"
    "│   │   └── phase1_demo.py            # Phase 1 Terminal Interactive Runner\n"
    "│   ├── phase_2/                      # Phase 2: Structured & Network Data\n"
    "│   │   ├── BinaryTree.py             # Administrative Zone Hierarchy Binary Tree\n"
    "│   │   ├── BinarySearchTree.py       # O(log N) Train Number Indexing BST\n"
    "│   │   ├── Graph.py                  # Railway Network Topology (Adjacency List, BFS, DFS)\n"
    "│   │   └── phase2_demo.py            # Phase 2 Terminal Interactive Runner\n"
    "│   ├── phase_3/                      # Phase 3: Searching, Sorting & Priority\n"
    "│   │   ├── Searching.py              # Linear Search vs. Binary Search with Diagrams\n"
    "│   │   ├── Sorting.py                # Stable Merge Sort with Tree Trace, Quick Sort, Insertion Sort\n"
    "│   │   ├── MinHeap.py                # 5-Tier Binary Min-Heap Priority Queue\n"
    "│   │   └── phase3_demo.py            # Phase 3 Terminal Interactive Runner\n"
    "│   └── phase_4/                      # Phase 4: Pure Greedy Algorithmic Optimization (CLO2)\n"
    "│       ├── GreedyScheduler.py        # Activity Selection, Interval Partitioning, Fractional Knapsack\n"
    "│       ├── README.md                 # Detailed Greedy Proofs, Complexity & Syllabus Mapping\n"
    "│       └── phase4_demo.py            # Phase 4 Terminal Demonstration & Decision Analysis\n"
    "│\n"
    "├── project/                          # Interactive Python Flask Web Dashboard\n"
    "│   ├── app.py                        # Flask Web Application Server & REST API Routes\n"
    "│   ├── engine/SRMSEngine.py          # Central Orchestrator Unifying All Phase Data Structures\n"
    "│   ├── structures/                   # Core Data Structure Python Bindings for Web UI\n"
    "│   ├── data/seedData.py              # Railway Fleet, Station Nodes & Parcel Consignments\n"
    "│   ├── templates/index.html          # Comprehensive Visualizer Interface (All 4 Phases)\n"
    "│   ├── static/index.css              # Responsive Design System, Variables & Dark Mode Styles\n"
    "│   └── requirements.txt              # Flask & Jinja2 Package Specifications\n"
    "│\n"
    "└── docs/                             # Documentation & Visual Artifacts\n"
    "    ├── screenshots/                  # High-Resolution Web UI Captures (7 Figures)\n"
    "    ├── Smart_Railway_Management_System_Complete_Report.docx # Master Word Document (45-50 Pages)\n"
    "    └── SMART_RAILWAY_MANAGEMENT_SYSTEM_REPORT.md           # Master Markdown Specification"
)
add_code(dir_tree, "Directory Tree Architecture of SRMS")

doc.add_page_break()

# ============================================================
# 6. WORKFLOW OF THE PROJECT
# ============================================================
add_h("6. WORKFLOW OF THE PROJECT", level=1)
add_p("The operational lifecycle of SRMS coordinates user commands, transactional updates, data structure traversals, and greedy optimizations through a structured, multi-tier pipeline:")

add_h("6.1. High-Level Architectural Pipeline", level=2)
add_bullet("Users interact through either the automated terminal suite (`python phases/run_all_phases.py`) or the interactive Flask web dashboard (`http://127.0.0.1:5000`).", "1. Request Ingestion: ")
add_bullet("The `SRMSEngine` class acts as the central facade, maintaining live in-memory instances of all Phase 1-4 data structures initialized with seed data (8 express trains, 12 junction stations, freight parcels).", "2. Engine Orchestration: ")
add_bullet("When a ticket is reserved, the passenger is added to the train's `LinkedList` in O(1) time, and the action is pushed to the `Stack`. If the train is full, the passenger enters the `Queue`. Cancellations trigger automatic promotion from the waitlist.", "3. Phase 1 Transaction Execution: ")
add_bullet("Train searches query the `BinarySearchTree` in O(log N) steps. Network path queries evaluate the `Graph` using BFS for minimum hops or DFS for complete corridor reachability.", "4. Phase 2 Hierarchical & Graph Queries: ")
add_bullet("Fleet sorting queries trigger `merge_sort` or `quick_sort` on demand. Waitlisted passengers are processed via the `MinHeap` priority queue, dispatching Medical and VIP passengers first.", "5. Phase 3 Analytics & Priority Dispatch: ")
add_bullet("The fleet timetable is analyzed by `GreedyScheduler`: Activity Selection picks maximum compatible trains for a single track; Interval Partitioning calculates the minimum platforms needed to prevent delays; and Fractional Knapsack maximizes parcel van freight revenue.", "6. Phase 4 Pure Greedy Optimization: ")
add_bullet("Results are formatted as structured JSON API payloads and rendered as interactive charts, ASCII timelines, and DOM tables.", "7. Decision Presentation: ")

add_h("6.2. Transactional State Lifecycle Diagram", level=2)
p_diag = doc.add_paragraph()
p_diag.alignment = WD_ALIGN_PARAGRAPH.CENTER
r_d = p_diag.add_run(
    "+-----------------------------------------------------------------------------------+\n"
    "|                    SRMS TRANSACTIONAL STATE LIFECYCLE                             |\n"
    "+-----------------------------------------------------------------------------------+\n"
    "                                                                                     \n"
    "  [ Passenger Reservation Request ]                                                 \n"
    "                 |                                                                   \n"
    "                 v                                                                   \n"
    "        Is Seat Available?                                                           \n"
    "          /             \\                                                           \n"
    "     YES /               \\ NO (Train Capacity Saturated)                            \n"
    "        v                 v                                                          \n"
    "  [ LinkedList.insert() ] [ Queue.enqueue() ]                                       \n"
    "  (Confirmed Manifest)    (FIFO Waitlist)                                           \n"
    "        |                       |                                                    \n"
    "        v                       |                                                    \n"
    "  [ Stack.push('book') ]        |                                                    \n"
    "  (Undo History Logged)         |                                                    \n"
    "                                |                                                    \n"
    "  [ Cancellation Event ]        |                                                    \n"
    "        |                       |                                                    \n"
    "        v                       |                                                    \n"
    "  [ LinkedList.delete() ]       |                                                    \n"
    "        |                       |                                                    \n"
    "        +-----------------------+                                                    \n"
    "        |                                                                            \n"
    "        v                                                                            \n"
    "  [ Queue.dequeue() ] ---> Promoted to Manifest! ---> [ Stack.push('promote') ]     \n"
    "                                                                                     \n"
    "  [ Counter Clerk Clicks 'UNDO' ]                                                   \n"
    "        |                                                                            \n"
    "        v                                                                            \n"
    "  [ Stack.pop() ] ---> Reverse last action & restore exact previous state!           \n"
    "+-----------------------------------------------------------------------------------+"
)
r_d.font.name = "Consolas"
r_d.font.size = Pt(8.5)
r_d.font.color.rgb = RGBColor(30, 58, 138)

doc.add_page_break()

# ============================================================
# 7. MODULES OF THE PROJECT
# ============================================================
add_h("7. MODULES OF THE PROJECT — PHASE-WISE EXPLANATION", level=1)
add_p("This chapter presents an exhaustive, phase-by-phase explanation of the design, execution, and mathematical properties of all data structures and algorithms implemented in SRMS.")

# --- 7.1. PHASE 1 ---
add_h("7.1. Phase 1: Core Data Handling (Linear Structures & Expression Evaluation)", level=2)
add_p("Phase 1 addresses foundational linear operations: dynamic passenger manifests, transactional rollbacks, chronological queueing, and formula parsing.")

add_h("A. Singly Linked List (`LinkedList.py`)", level=3)
add_p("A passenger manifest is inherently dynamic: passengers book and cancel tickets throughout the day. Using a contiguous array requires O(N) memory shifting on every intermediate deletion. A pointer-based Singly Linked List resolves this by allowing O(1) node deletion once the target node is located.")
add_bullet("Each node contains passenger attributes (id, name, age, seatNumber, status, priority, bookedAt) and a next pointer to the subsequent node.", "Node Structure (`LLNode`): ")
add_bullet("Traverses to the tail and links the new node in O(1) amortized time.", "Insertion (`insert`): ")
add_bullet("Searches for the target passenger using a predicate function, re-links pointers (`cur.next = cur.next.next`), and decrements the list size without memory shifting.", "Deletion (`delete`): ")
add_bullet("Extracts all confirmed passengers as a linear list for dashboard display in O(N) time.", "Traversal (`traverse`): ")

add_h("B. LIFO Transaction Undo Stack (`Stack.py`)", level=3)
add_p("Booking offices require the ability to instantly reverse mistake bookings or accidental cancellations. This requires reversing the most recent operation first—strict Last-In-First-Out (LIFO) order.")
add_bullet("Points to the most recent `StackAction` object (action type, description, timestamp, passengerId, trainId, seatNumber).", "Top Pointer: ")
add_bullet("Pushes a new transaction onto the stack in O(1) time.", "Push (`push`): ")
add_bullet("Removes and returns the top transaction in O(1) time. The engine inspects the action type: if 'book', it cancels the ticket; if 'cancel', it re-books the seat; if 'promote', it demotes the passenger back to the waitlist.", "Pop (`pop`): ")

add_h("C. FIFO Chronological Waitlist Queue (`Queue.py`)", level=3)
add_p("When a train reaches its confirmed seating capacity, subsequent booking requests must be held fairly. A First-In-First-Out (FIFO) queue guarantees that passengers who requested tickets first are served first when cancellations occur.")
add_bullet("Points to the earliest waitlisted passenger (dequeue point).", "Front Pointer: ")
add_bullet("Points to the latest waitlisted passenger (enqueue point).", "Rear Pointer: ")
add_bullet("Appends an overflow booking to the rear in O(1) time.", "Enqueue (`enqueue`): ")
add_bullet("Removes and promotes the earliest waitlisted passenger from the front in O(1) time.", "Dequeue (`dequeue`): ")

add_h("D. Shunting-Yard Postfix Calculator (`PostfixCalculator.py`)", level=3)
add_p("Railway tariff formulas combine base fares, distance coefficients, concession slabs, and taxes (e.g., `base + distance * rate - discount`). Infix notation is inherently ambiguous without parentheses. The system resolves this using Dijkstra's Shunting-Yard algorithm:")
add_bullet("Converts infix expressions into Reverse Polish Notation (RPN) using an operator stack and operator precedence rules (`*`, `/` > `+`, `-`).", "Infix-to-Postfix Conversion: ")
add_bullet("Scans postfix tokens from left to right: operands are pushed onto an evaluation stack; operators pop two operands, compute the result, and push it back. The final fare is computed in a single clean O(N) pass.", "Postfix Evaluation: ")

add_h("E. Concession Slab Analysis (`DiscountCalc.py`)", level=3)
add_p("Models passenger concession tiers (0% for <=100km, 5% for <=300km, 10% for <=500km, 15% for <=1000km, 20% for >1000km). Contrasts iterative accumulation against recursive call-stack overhead, proving that while both compute identical discounts, recursion incurs O(S) stack frame overhead where S is the number of slabs.")

add_tbl(
    ["Module / Operation", "Best Case", "Average Case", "Worst Case", "Space Complexity"],
    [
        ["LinkedList Insertion", "O(1)", "O(1)", "O(1)", "O(N)"],
        ["LinkedList Deletion", "O(1)", "O(N)", "O(N)", "O(1) auxiliary"],
        ["Stack Push / Pop / Peek", "O(1)", "O(1)", "O(1)", "O(N)"],
        ["Queue Enqueue / Dequeue", "O(1)", "O(1)", "O(1)", "O(N)"],
        ["Postfix Infix-to-Postfix", "O(N)", "O(N)", "O(N)", "O(N) stack"],
        ["Postfix Evaluation", "O(N)", "O(N)", "O(N)", "O(N) eval stack"],
        ["Discount Calculation (Iterative)", "O(1)", "O(S)", "O(S)", "O(1)"]
    ],
    "Phase 1 Asymptotic Complexity Analysis"
)

add_img("02_phase1_booking.png", "Phase 1 Ticket Booking visualizer showing interactive booking form, confirmed LinkedList manifest, FIFO waitlist queue, undo history stack, and postfix fare calculation.")

doc.add_page_break()

# --- 7.2. PHASE 2 ---
add_h("7.2. Phase 2: Hierarchical & Network Data Structures (Non-Linear Structures)", level=2)
add_p("Phase 2 captures the non-linear realities of railway systems: administrative organizational trees, rapid train indexing, and physical track topology.")

add_h("A. Administrative Binary Tree (`BinaryTree.py`)", level=3)
add_p("Railway governance is organized hierarchically: Railway Zones (e.g., Northern, Western) oversee multiple Divisions, which in turn oversee individual Stations. A flat relational table obscures these natural parent-child relationships. The Binary Tree models this hierarchy:")
add_bullet("Left child represents subdivisions or lexicographically lower entities; right child represents peer or higher entities.", "Hierarchical Nodes (`TreeNode`): ")
add_bullet("Traverses Left -> Root -> Right, extracting an alphabetized directory of administrative entities.", "In-Order Traversal: ")
add_bullet("Traverses level-by-level using an auxiliary queue, grouping entities by administrative tier (Zones at Level 0, Divisions at Level 1, Stations at Level 2).", "Level-Order Traversal: ")

add_h("B. Train Indexing Binary Search Tree (`BinarySearchTree.py`)", level=3)
add_p("Scanning thousands of train records linearly ($O(N)$) introduces latency. The Binary Search Tree indexes trains by unique 5-digit train numbers (`number`). For every node $N$, all nodes in $\text{Left}(N)$ have $\text{number} < N.\text{number}$, and all nodes in $\text{Right}(N)$ have $\text{number} > N.\text{number}$.")
add_bullet("Compares target train number with current node; recursively branches left if smaller or right if larger, halving the search space at each step in O(log N) average time. Every comparison is logged for visual tracing.", "Search with Step Tracking: ")
add_bullet("Implements the complete 3-case deletion algorithm: Case 1 (leaf node: set parent pointer to None); Case 2 (single child: link parent directly to child); Case 3 (two children: locate in-order successor—minimum node in right subtree—copy its data, and recursively delete the successor).", "Complete 3-Case Node Deletion: ")

add_h("C. Railway Network Adjacency List Graph (`Graph.py`)", level=3)
add_p("Track routes represent a cyclic, weighted graph where stations are vertices and rail lines are edges with distance (km) and fare (INR). Stored as an Adjacency List `Dict[str, List[GraphEdge]]`:")
add_bullet("Explores station neighbors level-by-level using a FIFO queue and a visited set. Guarantees finding the route with the absolute minimum number of station transfers (hops) in O(V + E) time.", "Breadth-First Search (BFS): ")
add_bullet("Recursively traverses along each track corridor as deep as possible before backtracking. Validates network connectivity and reachability between distant terminal hubs in O(V + E) time.", "Depth-First Search (DFS): ")

add_tbl(
    ["Module / Operation", "Best Case", "Average Case", "Worst Case", "Space Complexity"],
    [
        ["BST Search by Train Number", "O(1)", "O(log N)", "O(N) (skewed)", "O(N)"],
        ["BST Insertion", "O(1)", "O(log N)", "O(N)", "O(N)"],
        ["BST Deletion (3 Cases)", "O(1)", "O(log N)", "O(N)", "O(1) auxiliary"],
        ["Binary Tree In-Order / Level-Order", "O(N)", "O(N)", "O(N)", "O(N) queue/stack"],
        ["Graph Storage (Adjacency List)", "O(V + E)", "O(V + E)", "O(V + E)", "O(V + E)"],
        ["Graph BFS (Shortest Hops)", "O(1)", "O(V + E)", "O(V + E)", "O(V) queue"],
        ["Graph DFS (Reachability)", "O(1)", "O(V + E)", "O(V + E)", "O(V) call stack"]
    ],
    "Phase 2 Asymptotic Complexity Analysis"
)

add_img("03_phase2_trees_graphs.png", "Phase 2 visualizer showing the Administrative Binary Tree, BST train lookup with step-by-step comparison path, and Adjacency List Network Graph demonstrating BFS/DFS path traversal.")

doc.add_page_break()

# --- 7.3. PHASE 3 ---
add_h("7.3. Phase 3: Searching, Sorting & Priority Scheduling (Efficiency & Multi-Tier Queues)", level=2)
add_p("Phase 3 provides advanced fleet searching, divide-and-conquer sorting, and priority-based passenger dispatching.")

add_h("A. Searching Algorithms Suite (`Searching.py`)", level=3)
add_bullet("Scans train records item-by-item, checking case-insensitive substring matches against train names in O(N) time. Essential for partial name queries on unsorted data.", "Linear Search: ")
add_bullet("Pre-sorts train records in ascending order by train number. Tracks `low`, `mid`, and `high` pointers, discarding half the array each step. Logs comparison results (MATCH, GO_LEFT, GO_RIGHT) with ASCII pointer diagrams.", "Binary Search by Train Number: ")
add_bullet("Pre-sorts train records alphabetically by name and executes binary search using string comparisons.", "Binary Search by Train Name: ")

add_h("B. Sorting Algorithms Suite (`Sorting.py`)", level=3)
add_bullet("Pure recursive divide-and-conquer algorithm. Recursively splits array into left and right halves at `mid = len(arr) // 2` (Divide), then merges sorted halves using two pointers (Conquer). Guaranteed O(N log N) time in best, average, and worst cases. Stable: preserves relative order of equal keys. Records all divide and merge steps for visual rendering.", "Merge Sort (`merge_sort`): ")
add_bullet("Partitions elements around a median pivot into left (< pivot), equal (= pivot), and right (> pivot) subarrays. Fast average-case O(N log N) runtime.", "Quick Sort (`quick_sort`): ")
add_bullet("Incrementally builds sorted prefix. Demonstrates O(N) efficiency on nearly-sorted arrays.", "Insertion Sort (`insertion_sort`): ")

add_h("C. Binary Min-Heap Priority Queue (`MinHeap.py`)", level=3)
add_p("Railway waitlists are not homogeneous: defense personnel, medical emergencies, and senior citizens require priority over general bookings. The complete Binary Min-Heap priority queue enforces this:")
add_bullet("Stored inside a contiguous array where for every index i: Parent = (i-1)//2, Left Child = 2i+1, Right Child = 2i+2. Invariant: Priority(Parent) <= Priority(Child).", "Array-Backed Complete Tree: ")
add_bullet("Swaps child with parent while child priority < parent priority, restoring heap order in O(log N) time.", "Sift-Up (`heapify_up`): ")
add_bullet("Extracts root (highest priority item), moves last element to root, and sifts down by swapping with smaller child in O(log N) time.", "Sift-Down (`heapify_down`): ")
add_bullet("Priority 1: VIP / Medical Emergency; Priority 2: Senior Citizen / Divyangjan; Priority 3: Defense Personnel; Priority 4: Tatkal / Premium; Priority 5: General Public.", "Priority Tiers: ")

add_tbl(
    ["Algorithm / Structure", "Best Case", "Average Case", "Worst Case", "Space Complexity", "Stability"],
    [
        ["Linear Search", "O(1)", "O(N)", "O(N)", "O(1)", "N/A"],
        ["Binary Search", "O(1)", "O(log N)", "O(log N)", "O(1)", "N/A"],
        ["Merge Sort", "O(N log N)", "O(N log N)", "O(N log N)", "O(N)", "Stable"],
        ["Quick Sort", "O(N log N)", "O(N log N)", "O(N^2)", "O(log N) stack", "Unstable"],
        ["Insertion Sort", "O(N)", "O(N^2)", "O(N^2)", "O(1)", "Stable"],
        ["Min-Heap Insert", "O(1)", "O(log N)", "O(log N)", "O(N) array", "N/A"],
        ["Min-Heap Extract-Min", "O(log N)", "O(log N)", "O(log N)", "O(1) auxiliary", "N/A"]
    ],
    "Phase 3 Asymptotic Complexity Analysis"
)

add_img("04_phase3_fleet_analytics.png", "Phase 3 visualizer showing fleet performance analytics, Linear vs. Binary search comparison, step-by-step Merge Sort divide-and-conquer trace, and 5-tier Min-Heap priority waitlist dispatch.")

doc.add_page_break()

# --- 7.4. PHASE 4 ---
add_h("7.4. Phase 4: Pure Greedy Algorithmic Optimization Suite (CLO2 Optimization Paradigm)", level=2)
add_p("Phase 4 addresses core physical resource constraints strictly within the Greedy Algorithm paradigm (CLO2 syllabus competency). All non-greedy concepts—including Dijkstra's shortest path, Dynamic Programming (DP), Backtracking, and seat allocation permutations—are strictly excluded from this phase.")

add_h("A. Theoretical Foundations of the Greedy Paradigm", level=3)
add_p("A greedy algorithm builds a solution piece-by-piece, always choosing the next piece that offers the most immediate benefit (greedy-choice property) without reconsidering past decisions. For a greedy approach to yield a globally optimal solution, two conditions must hold:")
add_bullet("A globally optimal solution can be arrived at by making locally optimal (greedy) choices at each step.", "1. Greedy-Choice Property: ")
add_bullet("An optimal solution to the problem contains within it optimal solutions to sub-problems.", "2. Optimal Substructure: ")

add_h("B. Module 1: Greedy Activity Selection for Single-Platform Train Scheduling (CLRS 16.1)", level=3)
add_p("A major junction terminal operates 1 dedicated high-speed platform track. Given a set of N fleet trains S = {T1, T2, ..., TN}, each with arrival time a_i and departure time d_i (a_i < d_i), two trains are compatible if their intervals [a_i, d_i) and [a_j, d_j) do not overlap. Objective: Maximize the number of non-overlapping trains scheduled on this single track.")
add_bullet("Always select the compatible train with the earliest departure (finish) time d_k. This leaves the maximal remaining platform time for subsequent trains.", "Greedy Choice: ")
add_bullet("Let S be ordered by finish time d_1 <= d_2 <= ... <= d_N. Let B be an optimal subset whose first train is T_k. If T_k = T_1, the greedy choice is already in an optimal solution. If T_k != T_1, replace T_k with T_1 to form B' = (B \\ {T_k}) U {T_1}. Since d_1 <= d_k <= a_j for all subsequent trains T_j in B, T_1 cannot conflict with any remaining train. Thus |B'| = |B|, proving B' is also optimal. By induction, the greedy strategy is globally optimal.", "Optimality Proof by Substitution: ")
add_bullet("Candidate trains considered: 8. Selected: 3 trains (#12007 Gatimaan Express 08:10->09:50; #12626 Kerala Express 11:25->17:30; #12909 Maharaja Express 19:30->22:15). Track utilization achieved: 43.8% of daily operational hours.", "Fleet Trace Results: ")

add_img("05_phase4_activity_selection.png", "Phase 4 Greedy Activity Selection showing ASCII track timeline, step-by-step decision trace, and the optimal 3-train non-overlapping schedule.")

add_h("C. Module 2: Greedy Interval Partitioning for Minimum Platform Allocation", level=3)
add_p("To eliminate train holding delays outside signals, station management must assign every arriving train to a platform such that no two trains occupy the same platform concurrently. Objective: Partition N trains into the minimum number of platforms k.")
add_bullet("1. Sort all trains by arrival time a_1 <= a_2 <= ... <= a_N. 2. Maintain an array platform_free_at tracking the departure time of each platform's active train. 3. For each arriving train, greedily assign it to the lowest-numbered platform whose active train has already departed. 4. If all active platforms are busy, spawn a new platform k+1.", "Greedy Strategy: ")
add_bullet("Suppose the algorithm allocates d platforms. When platform d was opened for some train T_i, all existing d-1 platforms were occupied by trains whose departure times exceeded a_i. Thus, exactly d trains overlap concurrently at time a_i. No valid schedule can use fewer than d platforms because d trains require separate tracks simultaneously. Hence, d is minimal and globally optimal.", "Optimality Proof: ")
add_bullet("Platform 1 (2 trains): #12002 Shatabdi (06:00-14:00), #12001 Rajdhani (16:55-20:15). Platform 2 (2 trains): #12608 Brindavan (07:15-13:00), #12951 Duronto (17:25-21:55). Platform 3 (3 trains): #12007 Gatimaan (08:10-09:50), #12626 Kerala (11:25-17:30), #12909 Maharaja (19:30-22:15). Platform 4 (1 train): #12259 Garib Rath (20:00-23:30). Result: Minimum 4 platforms required; 0.0 minutes holding delay.", "Allocation Matrix on Fleet: ")

add_img("06_phase4_platform_allocation.png", "Phase 4 Greedy Interval Partitioning showing the minimum 4-platform assignment matrix and chronological event allocation trace.")

add_h("D. Module 3: Greedy Fractional Knapsack for Parcel Van Cargo Payload Yield (CLRS 16.2)", level=3)
add_p("High-speed parcel vans attached to express passenger trains have a weight payload limit W = 600 kg. Given M commercial parcel consignments with weight w_i > 0 and commercial value v_i > 0, consignments can be fractionally divided. Objective: Maximize total freight revenue under payload capacity.")
add_bullet("Calculate value density ratio r_i = v_i / w_i (INR/kg). Sort parcels descending by value density. Greedily pack 100% of highest-density parcels, fractionally dividing the boundary parcel to saturate payload to exactly 100.0%.", "Greedy Choice: ")
add_bullet("Suppose an optimal solution does not pack the highest-density available parcel k to its maximum extent. Then there exists a lower-density parcel j with r_j < r_k. Replacing an amount epsilon of parcel j with parcel k increases total value by epsilon * (r_k - r_j) > 0, contradicting optimality. Hence the greedy choice is globally optimal.", "Optimality Proof: ")
add_bullet("Van capacity: 600.0 kg. Dispatched packages: PKG-08 Cryogenic Samples (50kg, Rs.30,000 [FULL]); PKG-03 Semiconductor Parts (60kg, Rs.32,000 [FULL]); PKG-06 Security Documents (40kg, Rs.15,000 [FULL]); PKG-04 Defense Relays (110kg, Rs.38,000 [FULL]); PKG-01 Life-Saving Vaccines (80kg, Rs.24,000 [FULL]); PKG-02 Perishable Produce (140kg, Rs.18,000 [FULL]); PKG-05 E-Commerce Air Cargo (120kg out of 220kg taken, 54.5%, Rs.14,170 [FRACTION]). Total revenue: INR 171,170.00 at 100% van fill.", "Optimization Results: ")

add_img("07_phase4_cargo_knapsack.png", "Phase 4 Greedy Fractional Knapsack optimizer showing parcels ranked by value density, boundary item fractioning, and 100% vehicle fill.")

add_h("E. Integrated Operational Decision Analysis (CLO2 Alignment)", level=3)
add_tbl(
    ["Operational Metric", "Greedy Result", "Asymptotic Complexity", "Practical Railway Domain Impact"],
    [
        ["Max Trains Scheduled on 1 Track", "3 Express Trains", "O(N log N)", "Maximizes platform throughput with zero conflicting movements"],
        ["Single-Platform Track Utilization", "43.8% of daily hours", "O(N) scan", "Minimizes idle track waste while allowing maintenance buffers"],
        ["Minimum Station Platforms Needed", "4 Platforms", "O(N log N)", "Sizes station layout to eliminate train holding queues outside signals"],
        ["Peak Concurrent Fleet Traffic", "4 Simultaneous Trains", "O(N) timeline", "Prevents electrical substation overload and interlocking bottlenecks"],
        ["Express Cargo Revenue Yield", "INR 171,170.00", "O(M log M)", "Maximizes express freight density at 100% saturated vehicle weight"]
    ],
    "Phase 4 Operational Decision Synthesis"
)

doc.add_page_break()

# ============================================================
# 8. SOURCE CODE (FUNCTIONAL CODE STRUCTURE)
# ============================================================
add_h("8. SOURCE CODE (FUNCTIONAL CODE STRUCTURE)", level=1)
add_p("This chapter provides the complete functional source code structures across all four phases of the Smart Railway Management System, demonstrating clean software architecture and algorithmic purity.")

add_h("8.1. Phase 1 Functional Code Structure", level=2)
add_code(code_linked_list, "LinkedList.py — Generic Passenger Manifest Singly Linked List")
add_code(code_stack, "Stack.py — Generic LIFO Transaction Undo Stack")
add_code(code_queue, "Queue.py — Generic FIFO Chronological Waitlist Queue")
add_code(code_postfix, "PostfixCalculator.py — Shunting-Yard Infix-to-Postfix & Stack Evaluator")
add_code(code_discount, "DiscountCalc.py — Recursive vs. Iterative Concession Slab Analysis")

doc.add_page_break()

add_h("8.2. Phase 2 Functional Code Structure", level=2)
add_code(code_binary_tree, "BinaryTree.py — Administrative Zone Hierarchy Binary Tree")
add_code(code_bst, "BinarySearchTree.py — Train Indexing BST with 3-Case Deletion")
add_code(code_graph, "Graph.py — Railway Network Adjacency List Graph with BFS/DFS")

doc.add_page_break()

add_h("8.3. Phase 3 Functional Code Structure", level=2)
add_code(code_searching, "Searching.py — Linear Search & Binary Search (Number & Name)")
add_code(code_sorting, "Sorting.py — Stable Merge Sort, Quick Sort & Insertion Sort")
add_code(code_min_heap, "MinHeap.py — 5-Tier Binary Min-Heap Priority Queue")

doc.add_page_break()

add_h("8.4. Phase 4 Functional Code Structure (Pure Greedy Optimization)", level=2)
add_code(code_greedy, "GreedyScheduler.py — Pure Greedy Optimization Suite (Activity Selection, Interval Partitioning, Fractional Knapsack)")

doc.add_page_break()

# ============================================================
# 9. FEATURES OF THE PROJECT
# ============================================================
add_h("9. FEATURES OF THE PROJECT", level=1)
add_p("The Smart Railway Management System integrates a comprehensive suite of algorithmic and operational features:")

add_bullet("Enables sub-millisecond passenger manifest booking and cancellations via pointer-relinking without contiguous array element-shifting overhead.", "1. Constant-Time Dynamic Reservations: ")
add_bullet("Guarantees reversible auditability for counter operators by recording bookings, cancellations, and promotions on a strict LIFO stack.", "2. Auditable Single-Click Undo System: ")
add_bullet("Resolves dynamic multi-term tariff formulas without mathematical ambiguity using Shunting-Yard infix-to-postfix parsing and stack evaluation.", "3. Stack-Based Dynamic Fare Engine: ")
add_bullet("Indexes 5-digit train numbers in a Binary Search Tree, reducing average search complexity from linear O(N) to logarithmic O(log N).", "4. Logarithmic Train Catalog Search: ")
add_bullet("Accurately determines minimum-transfer train routes using Breadth-First Search (BFS) and deep corridor reachability using Depth-First Search (DFS).", "5. Network Graph Connectivity Analysis: ")
add_bullet("Provides stable divide-and-conquer Merge Sort with interactive step-by-step tree visualization, alongside Quick Sort and Insertion Sort.", "6. Multi-Criteria Fleet Sorting Suite: ")
add_bullet("Measures real-time algorithm execution times in microseconds (μs), enabling empirical verification of theoretical big-O complexities.", "7. Empirical Micro-Benchmarking: ")
add_bullet("Dispatches waitlisted passengers according to human urgency (Medical/VIP, Senior Citizen, Defense, Tatkal, General) using an array-backed Binary Min-Heap.", "8. Multi-Tier Urgency Priority Dispatch: ")
add_bullet("Maximizes train throughput on high-speed single tracks using CLRS 16.1 Greedy Activity Selection.", "9. Single-Track Throughput Optimization: ")
add_bullet("Calculates the exact minimum platform count required at terminal junctions to guarantee zero train holding delays.", "10. Collision-Free Station Platform Sizing: ")
add_bullet("Maximizes parcel van freight revenue yield (INR/kg) at 100% capacity fill using CLRS 16.2 Greedy Fractional Knapsack.", "11. Express Freight Yield Maximization: ")
add_bullet("Operates both as standalone terminal Python suites with ASCII diagrams and as an interactive Flask web dashboard with live theme switching.", "12. Dual Terminal & Visualizer Modes: ")

doc.add_page_break()

# ============================================================
# 10. FUTURE ENHANCEMENTS
# ============================================================
add_h("10. FUTURE ENHANCEMENTS", level=1)
add_p("While SRMS fully satisfies all core curriculum and operational competencies, several industrial extensions can be explored in future development cycles:")

add_bullet("Upgrade the standard Binary Search Tree to a self-balancing AVL or Red-Black Tree. This guarantees worst-case O(log N) lookup, insertion, and deletion times even under strictly sequential train number insertions, eliminating tree skew.", "1. Self-Balancing Tree Indexing (AVL / Red-Black): ")
add_bullet("Incorporate an asynchronous persistence layer combining Redis (for in-memory heap/queue state) with PostgreSQL (for historical audit logs), ensuring full ACID transaction durability across system reboots.", "2. Hybrid In-Memory & Relational Persistence: ")
add_bullet("Extend the Greedy Interval Partitioning engine to dynamically adjust platform assignments in real time when incoming trains report transit delays, providing autonomous decision support to station masters.", "3. Dynamic Real-Time Delay Rescheduling: ")
add_bullet("Connect the Graph topology engine to simulated GPS telemetry feeds over MQTT, dynamically updating edge weights (travel times) in response to weather or maintenance track blocks.", "4. IoT Track Telemetry Simulator: ")
add_bullet("Expand platform allocation from isolated terminal stations to network-wide junction dispatching across adjacent terminal stations.", "5. Multi-Station Yard Network Optimization: ")

doc.add_page_break()

# ============================================================
# 11. CONCLUSION
# ============================================================
add_h("11. CONCLUSION", level=1)
add_p("The Smart Railway Management System (SRMS) proves that foundational principles of Data Structures and Algorithms provide superior efficiency, determinism, and scalability when addressing the complex logistical demands of the railway industry. By intentionally replacing generic black-box database queries with custom, specialized in-memory data structures, SRMS demonstrates marked operational advantages across all four phases:")

add_bullet("Phase 1 established linear data integrity, demonstrating O(1) manifest updates via Singly Linked Lists, auditable transaction rollbacks via LIFO Stacks, equitable waitlists via FIFO Queues, and robust formula parsing via Shunting-Yard Postfix evaluation.", "Linear Foundation: ")
add_bullet("Phase 2 captured real-world organizational and physical realities, mirroring administrative divisions via Binary Trees, accelerating train number searches to O(log N) via Binary Search Trees, and validating track connectivity via Adjacency List Graphs with BFS and DFS traversals.", "Hierarchical & Network Reality: ")
add_bullet("Phase 3 optimized operational efficiency, pairing Linear and Binary Search with Stable Merge Sort divide-and-conquer tracing, while ensuring humane, urgency-aware waitlist dispatching through a 5-tier Binary Min-Heap Priority Queue.", "Search, Sort & Priority Execution: ")
add_bullet("Phase 4 resolved physical resource constraints strictly within the Greedy Algorithm paradigm (CLO2), mathematically demonstrating that earliest-departure Activity Selection maximizes track throughput, chronological Interval Partitioning eliminates train holding delays with minimum platform construction, and value-density Fractional Knapsack packing maximizes freight revenue yield.", "Pure Greedy Optimization (CLO2): ")

add_p("Accompanied by rigorous mathematical proofs, comprehensive asymptotic complexity analyses, 100% verified terminal test suites, and an interactive Flask web visualizer, SRMS serves as an exemplary, production-grade technical project report and algorithmic blueprint for modern transportation informatics.")

# Save Word Document
doc.save(output_docx)
print(f"Generated Master Word Document: {output_docx}")

# Copy to artifact directory
art_docx = os.path.join(art_dir, "Smart_Railway_Management_System_Complete_Report.docx")
shutil.copy2(output_docx, art_docx)
print(f"Copied to Artifacts: {art_docx}")
