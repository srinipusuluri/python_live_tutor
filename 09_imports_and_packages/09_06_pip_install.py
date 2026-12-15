r"""Python Zero-to-Practice | 09 Imports & packages | Lesson 06: pip install

pip is Python's package installer. Use it in a terminal or notebook to install
third-party packages, commonly with python -m pip install package-name. A
virtual environment helps isolate project dependencies.

Run:  python 09_06_pip_install.py

Expected output:
    Python: 3.x.x
    pip installs packages into a Python environment.
"""

# Run this in a terminal or a Colab cell:
# python -m pip install pandas

# Then import it in Python:
import sys  # Import the module so its tools are available
print("Python:", sys.version.split()[0])  # Display this value in the output
print("pip installs packages into a Python environment.")  # Display this value in the output
