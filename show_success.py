import json

with open("test_results.json", "r", encoding="utf-8") as f:
    results = json.load(f)

success_models = [r for r in results if r["status"] == "success"]
print(f"Total Success: {len(success_models)}")
for sm in success_models:
    print(f"ID: {sm['id']}, Name: {sm['name']}, Version: {sm['version']}, Reply: {sm['reply']}")
