import os
import hashlib

def file_hash(path):
    with open(path, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()

files = {}
duplicates = {}

folder = "."

for root, _, fs in os.walk(folder):
    for name in fs:
        p = os.path.join(root, name)
        h = file_hash(p)

        if h not in files:
            files[h] = p
        else:
            duplicates.setdefault(h, []).append(p)

if not duplicates:
    print("No duplicates found!")
    exit()

print("\nDuplicate files found:\n")
for h, dups in duplicates.items():
    print(f"Original: {files[h]}")
    for i, dup in enumerate(dups, 1):
        print(f"  {i}. {dup}")

choice = input("\nDelete duplicates?\n1) Yes all\n2) Choose\n3) No\n> ")

if choice == "1":
    for dups in duplicates.values():
        for dup in dups:
            os.remove(dup)
    print("All duplicates deleted.")

elif choice == "2":
    for h, dups in duplicates.items():
        for i, dup in enumerate(dups, 1):
            c = input(f"Delete {dup}? (y/n): ")
            if c.lower() == "y":
                os.remove(dup)
                print("Deleted:", dup)

else:
    print("Nothing deleted.")
