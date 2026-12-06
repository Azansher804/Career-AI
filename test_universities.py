import sys
sys.path.insert(0, r"d:/AI Projects/Career AI")

import university_data

print("Total universities:", len(university_data.UNIVERSITIES))

# Find Faisalabad universities
fua = [u for u in university_data.UNIVERSITIES if u['city'] == 'Faisalabad']
print("\nFaisalabad universities:")
for u in fua:
    print(f"  - {u['name']}")
    print(f"    Province: {u['province']}")
    print(f"    Programs: {[p['name'] for p in u['programs']]}")
    print(f"    Link: {u.get('link', 'N/A')}")
    print()

# Test city filter
print("Testing city filter 'Faisalabad':")
filtered = [u for u in university_data.UNIVERSITIES if u.get('city', '').lower() == 'faisalabad']
print(f"  Found {len(filtered)} universities in Faisalabad")

# Test province filter
print("\nTesting province filter 'Punjab':")
filtered_prov = [u for u in university_data.UNIVERSITIES if u.get('province', '').lower() == 'punjab']
print(f"  Found {len(filtered_prov)} universities in Punjab")

# Test that existing universities are still there
print("\nTotal universities still includes all:", len(university_data.UNIVERSITIES))
print("NUST still present:", any('NUST' in u['name'] for u in university_data.UNIVERSITIES))
print("LUMS still present:", any('LUMS' in u['name'] for u in university_data.UNIVERSITIES))