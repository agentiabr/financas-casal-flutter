# -*- coding: utf-8 -*-
import urllib.request
import json
import time
import sys

def monitor_until_ready():
    tag = "v2.1.241"
    url_release = f"https://api.github.com/repos/agentiabr/financas-casal-flutter/releases/tags/{tag}"
    url_runs = "https://api.github.com/repos/agentiabr/financas-casal-flutter/actions/runs?per_page=5"

    print(f"Monitorando compilacao e upload dos APKs para {tag}...")

    start_time = time.time()
    while True:
        # 1. Verifica se a Release ja tem os APKs anexados
        try:
            req = urllib.request.Request(url_release, headers={'User-Agent': 'ControlPig-Verifier'})
            with urllib.request.urlopen(req) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                assets = data.get('assets', [])
                if len(assets) >= 3:
                    print("\n[SUCESSO] Todos os APKs estao prontos e liberados para download!")
                    for a in assets:
                        print(f" - {a.get('name')}: {a.get('browser_download_url')}")
                    return True
                elif len(assets) > 0:
                    print(f"\n[PARCIAL] {len(assets)} APKs anexados... aguardando restante...")
        except urllib.error.HTTPError as e:
            pass # ainda 404, workflow ainda compilando
        except Exception as e:
            print("Erro:", e)

        # 2. Verifica status do workflow
        try:
            req_r = urllib.request.Request(url_runs, headers={'User-Agent': 'ControlPig-Verifier'})
            with urllib.request.urlopen(req_r) as resp:
                runs_data = json.loads(resp.read().decode('utf-8'))
                for r in runs_data.get('workflow_runs', []):
                    if r.get('head_branch') == tag:
                        status = r.get('status')
                        conclusion = r.get('conclusion')
                        elapsed = int(time.time() - start_time)
                        sys.stdout.write(f"\rAguardando compilacao ({elapsed}s decorridos) - Status: {status}...")
                        sys.stdout.flush()
                        if status == 'completed' and conclusion == 'failure':
                            print(f"\n[ERRO] Workflow falhou! ID: {r.get('id')}")
                            return False
        except Exception:
            pass

        time.sleep(10)

if __name__ == '__main__':
    monitor_until_ready()
