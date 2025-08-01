import json

def generate_report(results, output_file="report.json"):
    with open(output_file, 'w') as file:
        json.dump(results, file, indent=4)
    print(f"\n✅ Report saved successfully to '{output_file}'")
