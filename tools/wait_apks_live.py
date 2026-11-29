# -*- coding: utf-8 -*-
import urllib.request
import json
import time
import sys

def check_release():
    url = 'https://api.github.com/repos/agentiabr/financas-casal-flutter/releases/tags/v2.1.241'
    req = urllib.request.Request(url, headers={'User-Agent': 'ControlPig-Verifier'})
    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            assets = data.get('assets', [])
            print(f"Release v2.1.241 encontrada! Total de arquivos anexados: {len(assets)}")
            for a in assets:
                print(f" - {a.get('name')}: {a.get('size')} bytes (Download: {a.get('browser_download_url')})")
            return len(assets) > 0
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print("Release v2.1.241 ainda nao criada no GitHub (compilacao em andamento).")
        else:
            print(f"HTTPError: {e.code}")
        return False
    except Exception as e:
        print("Erro:", e)
        return False

def check_run_progress():
    url = 'https://api.github.com/repos/agentiabr/financas-casal-flutter/actions/runs?per_page=5'
    req = urllib.request.Request(url, headers={'User-Agent': 'ControlPig-Verifier'})
    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            runs = data.get('workflow_runs', [])
            for r in runs:
                if r.get('head_branch') == 'v2.1.241':
                    print(f"Build da Tag v2.1.241 (ID {r.get('id')}): Status = {r.get('status')} | Conclusion = {r.get('conclusion')}")
                    return r
    except Exception as e:
        print("Erro consultando runs:", e)
    return None

if __name__ == '__main__':
    print("=== VERIFICANDO RELEASE ===")
    has_assets = check_release()
    print("\n=== STATUS DO WORKFLOW DA TAG ===")
    check_run_progress()
