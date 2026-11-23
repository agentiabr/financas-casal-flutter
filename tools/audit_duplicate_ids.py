import re

with open('assets/index.html', 'r', encoding='utf-8', errors='ignore') as f:
    lines = f.readlines()

id_pattern = re.compile(r'id=[\'"]([^\'"]+)[\'"]')
id_locations = {}

for idx, line in enumerate(lines, 1):
    matches = id_pattern.findall(line)
    for m in matches:
        id_locations.setdefault(m, []).append((idx, line.strip()))

duplicated_ids = {k: v for k, v in id_locations.items() if len(v) > 1}

print(f"Total de IDs duplicados: {len(duplicated_ids)}")
for k, v in sorted(duplicated_ids.items(), key=lambda x: -len(x[1])):
    print(f"\nID: '{k}' (aparece {len(v)} vezes)")
    for line_num, line_str in v[:4]:
        print(f"   L{line_num}: {line_str[:90]}")
