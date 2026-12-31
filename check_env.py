import sys

print("Python version:", sys.version.split()[0])

if sys.version_info >= (3, 11):
    print("Environment check: PASSED")
else:
    print("Environment check: FAILED")
    sys.exit(1)