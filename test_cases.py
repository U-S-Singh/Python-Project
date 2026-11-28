"""Runs the 4 test cases from the problem statement and prints PASS/FAIL.
Each test runs in a fresh empty folder so old data never affects it."""
import subprocess, sys, tempfile, os

PROGRAM = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expense_manager.py")

TESTS = [
    ("Test Case 1: Normal Input",
     "1\n5000\n5\n",
     ["Monthly budget set: 5000"]),
    ("Test Case 2: Boundary / Minimum Input",
     "1\n1000\n2\n2026-10-05\nFood\n1000\n5\n",
     ["Expense saved.", "Total spent 1000 | Remaining 0", "Budget fully used (100.00%)."]),
    ("Test Case 3(a): Invalid amount",
     "2\n2026-10-05\nFood\n-200\n5\n",
     ["Invalid amount. Amount must be a positive number."]),
    ("Test Case 3(b): Invalid date",
     "2\n05-10-2026\nFood\n200\n5\n",
     ["Invalid date. Use YYYY-MM-DD."]),
    ("Test Case 4: Different Valid Scenario",
     "1\n5000\n2\n2026-10-01\nFood\n1500\n2\n2026-10-02\nTravel\n1000\n"
     "2\n2026-10-03\nFood\n1700\n4\n5\n",
     ["Food 3200 | Travel 1000", "Total spent 4200 | Remaining 800",
      "Warning: 84.00% of the budget used."]),
]

passed = 0
for name, keys, expected in TESTS:
    with tempfile.TemporaryDirectory() as folder:
        result = subprocess.run([sys.executable, PROGRAM], input=keys, text=True,
                                capture_output=True, cwd=folder)
        out = result.stdout
    ok = all(line in out for line in expected)
    passed += ok
    print(("PASS  " if ok else "FAIL  ") + name)
    if not ok:
        print(out)
        print("ERROR MESSAGE:", result.stderr)
print(f"\n{passed}/{len(TESTS)} test cases passed")
