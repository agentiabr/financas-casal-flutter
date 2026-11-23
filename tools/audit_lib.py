import os

for root, dirs, files in os.walk('lib'):
    for f in files:
        if f.endswith('.dart'):
            p = os.path.join(root, f)
            with open(p, 'r', encoding='utf-8') as fp:
                lines = len(fp.readlines())
            print(f"{p}: {lines} lines")
