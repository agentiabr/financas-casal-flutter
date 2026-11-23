import os
import re

html_path = 'assets/index.html'

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

total_lines = content.count('\n') + 1
total_bytes = len(content.encode('utf-8'))
total_chars = len(content)

print(f"Total lines: {total_lines}")
print(f"Total size: {total_bytes / (1024*1024):.2f} MB ({total_bytes} bytes)")

# 1. Contagem de tags <style> e <script>
styles = re.findall(r'<style\b[^>]*>', content, re.IGNORECASE)
scripts = re.findall(r'<script\b[^>]*>', content, re.IGNORECASE)
print(f"Total <style> blocks: {len(styles)}")
print(f"Total <script> blocks: {len(scripts)}")

# 2. Procurar duplicidade de IDs no DOM
id_matches = re.findall(r'\bid=["\']([^"\']+)["\']', content)
from collections import Counter
id_counts = Counter(id_matches)
duplicates = {k: v for k, v in id_counts.items() if v > 1}
print(f"Total unique IDs: {len(id_counts)}")
print(f"Duplicate IDs found: {len(duplicates)}")
for k, v in list(duplicates.items())[:15]:
    print(f"  ID '{k}': {v} occurrences")

# 3. Procurar funções JS declaradas mais de uma vez (function name(...) ou window.name = function(...))
fn_declarations = re.findall(r'\bfunction\s+([a-zA-Z0-9_$]+)\s*\(', content)
win_fn_declarations = re.findall(r'window\.([a-zA-Z0-9_$]+)\s*=\s*function', content)
all_fns = fn_declarations + win_fn_declarations
fn_counts = Counter(all_fns)
dup_fns = {k: v for k, v in fn_counts.items() if v > 1}
print(f"\nTotal JS function declarations: {len(all_fns)}")
print(f"Duplicate function declarations: {len(dup_fns)}")
for k, v in list(dup_fns.items())[:20]:
    print(f"  Function '{k}': {v} times defined")
