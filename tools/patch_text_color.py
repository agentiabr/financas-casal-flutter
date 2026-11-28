# -*- coding: utf-8 -*-
path = "assets/index.html"
with open(path, "r", encoding="utf-8") as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if "whitespace-pre-wrap leading-relaxed font-normal" in l and "${escapeHtml(m.text" in l:
        lines[i] = l.replace("font-normal", "font-normal text-[#111b21]")
        print("Updated line", i + 1)
        break

with open(path, "w", encoding="utf-8") as f:
    f.writelines(lines)
