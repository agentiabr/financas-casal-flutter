# 1. Update pubspec.yaml
with open('pubspec.yaml', 'r', encoding='utf-8') as f:
    pub = f.read()

target_pub = "version: 2.1.153+231"
replacement_pub = "version: 2.1.154+232"

if target_pub in pub:
    pub = pub.replace(target_pub, replacement_pub)
    with open('pubspec.yaml', 'w', encoding='utf-8') as f:
        f.write(pub)
    print('SUCCESS: pubspec.yaml bumped to 2.1.154+232')
else:
    print('ERROR: target_pub not found')

# 2. Update assets/index.html version badge / string if present
with open('assets/index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

target_idx = "v2.1.153"
replacement_idx = "v2.1.154"

if target_idx in idx:
    idx = idx.replace(target_idx, replacement_idx)
    with open('assets/index.html', 'w', encoding='utf-8') as f:
        f.write(idx)
    print(f'SUCCESS: assets/index.html version bumped to v2.1.154')
else:
    print('NOTE: target_idx not found or already updated')
