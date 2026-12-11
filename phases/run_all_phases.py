# ============================================================
# MASTER TERMINAL RUNNER FOR ALL 4 PHASES (PYTHON)
# ============================================================

from phase_1.phase1_demo import run_phase1
from phase_2.phase2_demo import run_phase2
from phase_3.phase3_demo import run_phase3
from phase_4.phase4_demo import run_phase4

def main():
    print("\n" + "#" * 60)
    print(" SMART RAILWAY MANAGEMENT SYSTEM (SRMS)")
    print(" Master Terminal Suite — All 4 Algorithmic Phases (Python)")
    print("#" * 60 + "\n")

    run_phase1()
    run_phase2()
    run_phase3()
    run_phase4()

    print("#" * 60)
    print(" ALL 4 PHASES COMPLETED SUCCESSFULLY IN PYTHON!")
    print("#" * 60 + "\n")

if __name__ == "__main__":
    main()
