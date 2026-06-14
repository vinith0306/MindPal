import pytest
import sys
import os

def run_and_filter(test_file, test_type):
    print(f"\n--- Running {test_type} Tests ---")
    
    # Run pytest and capture output
    # -q: quiet
    # -rP: show output for passed tests (we'll parse this or just list them)
    # Actually, simpler: define a custom hook or just run and parse output?
    # Let's use the -v flag to see test names and grep for PASSED.
    
    import subprocess
    cmd = [sys.executable, "-m", "pytest", "-v", test_file]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
    except Exception as e:
        print(f"Error running pytest: {e}")
        return

    lines = result.stdout.splitlines()
    passing_tests = []
    
    for line in lines:
        if "PASSED" in line:
            # Extract test name. Format usually: tests/test_file.py::test_name PASSED ...
            parts = line.split("::")
            if len(parts) > 1:
                test_name_part = parts[1]
                test_name = test_name_part.split(" ")[0]
                passing_tests.append(test_name)
    
    if passing_tests:
        print(f"Passing {test_type} Tests ({len(passing_tests)}):")
        for t in passing_tests:
            print(f"  [PASS] {t}")
    else:
        print(f"No passing {test_type} tests found.")
        # Print stderr if something went wrong
        if result.returncode != 0 and not passing_tests:
             print("DEBUG INFO (OUTPUT):")
             print(result.stdout)
             print(result.stderr)

if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    test_dir = os.path.join(base_dir, "tests")
    
    run_and_filter(os.path.join(test_dir, "test_unit.py"), "Unit")
    run_and_filter(os.path.join(test_dir, "test_integration.py"), "Integration")
    run_and_filter(os.path.join(test_dir, "test_system.py"), "System")
