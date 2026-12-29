import sys
import platform
print("PYTHON ENVIRONMENT CHECK")
print("Python version:", sys.version)
print("Python executable:", sys.executable)
print("Operating system:", platform.platform())
try:
    import pip
    print("pip version:", pip.__version__)
except ImportError:
    print("pip module not found in this interpreter")
print("Arithmetic test: 10 + 5 =", 10 + 5)