"""Stop the rebuild unless the three frozen controls passed. Usage: python -I gate.py"""
import os, sys, json
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
ok = {"control1_injection_recovery": json.load(open(f"{OUT}/validate_result.json"))["control1_pass"],
      "control2_null_uniformity": json.load(open(f"{OUT}/null_result.json"))["control2_pass"],
      "control3_positive_control": json.load(open(f"{OUT}/posctrl_main_result.json"))["control3_pass"]}
print("controls:", ok)
sys.exit(0 if all(ok.values()) else 1)
