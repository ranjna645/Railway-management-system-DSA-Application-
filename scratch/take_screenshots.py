import subprocess
import os
import time
import shutil

edge_exe = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if not os.path.exists(edge_exe):
    edge_exe = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"

project_screenshots_dir = r"c:\Users\RANJNA\Downloads\train management system\docs\screenshots"
artifact_screenshots_dir = r"C:\Users\RANJNA\.gemini\antigravity-ide\brain\ad85d56b-a9af-448d-84bb-d8529204cf05\screenshots"

os.makedirs(project_screenshots_dir, exist_ok=True)
os.makedirs(artifact_screenshots_dir, exist_ok=True)

targets = [
    ("01_dashboard.png", "http://127.0.0.1:5000/?page=dashboard"),
    ("02_phase1_booking.png", "http://127.0.0.1:5000/?page=booking"),
    ("03_phase2_trees_graphs.png", "http://127.0.0.1:5000/?page=station-tree"),
    ("04_phase3_fleet_analytics.png", "http://127.0.0.1:5000/?page=train-search"),
    ("05_phase4_activity_selection.png", "http://127.0.0.1:5000/?page=phase4&tab=activity"),
    ("06_phase4_platform_allocation.png", "http://127.0.0.1:5000/?page=phase4&tab=platform"),
    ("07_phase4_cargo_knapsack.png", "http://127.0.0.1:5000/?page=phase4&tab=cargo"),
]

for filename, url in targets:
    out_file = os.path.join(project_screenshots_dir, filename)
    cmd = [
        edge_exe,
        "--headless=new",
        "--disable-gpu",
        "--window-size=1440,1080",
        "--virtual-time-budget=4000",
        f"--screenshot={out_file}",
        url
    ]
    print(f"Capturing: {filename} from {url}")
    subprocess.run(cmd, check=True)
    if os.path.exists(out_file):
        art_file = os.path.join(artifact_screenshots_dir, filename)
        shutil.copy2(out_file, art_file)
        print(f"Saved: {out_file} ({os.path.getsize(out_file)} bytes)")
    else:
        print(f"Failed to capture {filename}")

print("\nAll screenshots captured successfully!")
