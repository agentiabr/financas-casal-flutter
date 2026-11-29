# -*- coding: utf-8 -*-
import urllib.request
import json
import time
import sys

def monitor_release_242():
    tag = "v2.1.242"
    url_release = f"https://api.github.com/repos/agentiabr/financas-casal-flutter/releases/tags/{tag}"
    url_runs = "https://api.github.com/repos/agentiabr/financas-casal-flutter/actions/runs?per_page=5"

    print(f"Monitorando compilacao e upload dos APKs para {tag}...")

    start_time = time.time()
    while True:
        try:
            req = urllib.request.Request(url_release, headers={'User-Agent': 'ControlPig-Verifier'})
            with urllib.request.urlopen(req) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                assets = data.get('assets', [])
                if len(assets) >= 3:
                    print(f"\n[SUCESSO] Todos os 3 APKs da versao {tag} estao publicados e prontos!")
                    for a in assets:
                        print(f" - {a.get('name')}: {a.get('browser_download_url')}")
                    return True
        except urllib.error.HTTPError:
            pass
        except Exception as e:
            print("Erro:", e)

        try:
            req_r = urllib.request.Request(url_runs, headers={'User-Agent': 'ControlPig-Verifier'})
            with urllib.request.urlopen(req_r) as resp:
                runs_data = json.loads(resp.read().decode('utf-8'))
                for r in runs_data.get('workflow_runs', []):
                    if r.get('head_branch') == tag:
                        status = r.get('status')
                        conclusion = r.get('conclusion')
                        elapsed = int(time.time() - start_time)
                        sys.stdout.write(f"\rCompilando {tag} ({elapsed}s) - Status: {status} | Conclusion: {conclusion}...")
                        sys.stdout.flush()
                        if status == 'completed' and conclusion == 'failure':
                            print(f"\n[ERRO] Workflow falhou! ID: {r.get('id')}")
                            return False
        except Exception:
            pass

        time.sleep(10)

if __name__ == '__main__':
    monitor_release_242()
