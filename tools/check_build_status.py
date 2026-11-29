# -*- coding: utf-8 -*-
import urllib.request
import json
import time
import sys

def check_status():
    url = 'https://api.github.com/repos/agentiabr/financas-casal-flutter/actions/runs?per_page=3'
    req = urllib.request.Request(url, headers={'User-Agent': 'ControlPig-Verifier'})
    try:
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            runs = data.get('workflow_runs', [])
            if not runs:
                print("Nenhuma execucao encontrada.")
                return None
            for r in runs:
                print(f"ID: {r.get('id')} | Status: {r.get('status')} | Conclusion: {r.get('conclusion')} | Event: {r.get('event')} | Head: {r.get('head_branch')}")
            return runs[0]
    except Exception as e:
        print("Erro ao consultar GitHub API:", e)
        return None

if __name__ == '__main__':
    check_status()
