import re

with open('assets/index.html', 'r', encoding='utf-8', errors='ignore') as f:
    lines = f.readlines()

fn_pattern = re.compile(r'^\s*(?:async\s+)?function\s+([a-zA-Z0-9_$]+)\s*\(')
window_fn_pattern = re.compile(r'^\s*window\.([a-zA-Z0-9_$]+)\s*=\s*(?:async\s*)?function')

funcs = {}

for idx, line in enumerate(lines, 1):
    m = fn_pattern.match(line)
    if m:
        funcs.setdefault(m.group(1), []).append(idx)
    else:
        m2 = window_fn_pattern.match(line)
        if m2:
            funcs.setdefault(m2.group(1), []).append(idx)

dupes = {k: v for k, v in funcs.items() if len(v) > 1}
print(f"Total de funcoes com multiplas declaracoes: {len(dupes)}")

# Rank by count
for k, v in sorted(dupes.items(), key=lambda x: -len(x[1]))[:25]:
    print(f"Funcao '{k}': {len(v)} declaracoes nas linhas {v}")
