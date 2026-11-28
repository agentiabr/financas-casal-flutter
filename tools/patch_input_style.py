# -*- coding: utf-8 -*-
path = "assets/index.html"
with open(path, "r", encoding="utf-8") as f:
    c = f.read()

target = 'class="flex-1 bg-transparent text-slate-900 dark:text-white py-1.5 text-xs sm:text-sm focus:outline-none placeholder-slate-400 min-w-0"'
replacement = 'class="flex-1 bg-transparent text-slate-900 py-1.5 text-xs sm:text-sm focus:outline-none placeholder-slate-400 min-w-0" style="color: #111827 !important;"'

if target in c:
    c = c.replace(target, replacement, 1)
    with open(path, "w", encoding="utf-8") as f:
        f.write(c)
    print("chatMessageInput style pinned!")
else:
    print("Target not found")
