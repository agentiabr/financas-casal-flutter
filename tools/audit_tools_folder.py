import os

tools_dir = 'tools'
files = [f for f in os.listdir(tools_dir) if os.path.isfile(os.path.join(tools_dir, f))]
print(f"Total files in tools/: {len(files)}")

# Tipos de arquivos
py_files = [f for f in files if f.endswith('.py')]
txt_files = [f for f in files if f.endswith('.txt')]
js_files = [f for f in files if f.endswith('.js')]
print(f"Python scripts: {len(py_files)}, Txt files: {len(txt_files)}, JS files: {len(js_files)}")

# Scripts de bump e wait de versões antigas
old_bump = [f for f in py_files if 'bump_version_' in f or 'wait_and_qr_' in f or 'wait_apks_' in f]
print(f"Old version-specific build tools: {len(old_bump)}")
for f in old_bump[:10]:
    print("  ", f)
