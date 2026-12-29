import sys
import platform
print("CHALLENGE 22 — DEVELOPMENT ENVIRONMENT CHECK")
print("Python runtime:", sys.version)
print("Executable:", sys.executable)
print("Operating system:", platform.platform())
try:
    import pip
    print("pip:", pip.__version__)
except ImportError:
    print("pip not available for this interpreter")
print("IDE: Visual Studio Code (record installed version separately)")
