import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ym_checker import exact_spectrum
from ym_generate import make_task
from ym_full_runner import FORMS
import numpy as np
BASELINE = open('/tmp/materials.py').read()  # not used
