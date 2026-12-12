import runpy


module = runpy.run_path("forgetting.py")
found = module["drops"]({"old": 0.90, "keep": 0.80}, {"old": 0.60, "keep": 0.75}, 0.10)
assert found == [("old", 0.30000000000000004)]
print("forgetting test passed")
