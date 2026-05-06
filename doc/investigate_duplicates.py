import os

def investigate_duplicates(pot_file):
    location_counts = {}
    
    with open(pot_file, 'r', encoding='utf-8') as file:
        lines = file.readlines()
        for line in lines:
            if line.startswith('#:'):
                location = line.strip()
                if location not in location_counts:
                    location_counts[location] = 0
                location_counts[location] += 1
    
    duplicates = {loc: count for loc, count in location_counts.items() if count > 1}
    
    if duplicates:
        print("Duplicate locations found:")
        for loc, count in duplicates.items():
            print(f"{loc}: {count} times")
    else:
        print("No duplicate locations found.")

if __name__ == "__main__":
    pot_file_path = "_build/gettext/changes.pot"
    if os.path.exists(pot_file_path):
        investigate_duplicates(pot_file_path)
    else:
        print(f"{pot_file_path} does not exist.")
