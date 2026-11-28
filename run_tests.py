"""Runs every test_* function in tests.py; exits 1 on the first failure."""
import tests

for name in sorted(dir(tests)):
    if name.startswith("test_"):
        getattr(tests, name)()
print("all tests passed")