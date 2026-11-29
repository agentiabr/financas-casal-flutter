# -*- coding: utf-8 -*-
path = "assets/index.html"
with open(path, "r", encoding="utf-8") as f:
    lines = f.readlines()

start_idx = None
end_idx = None

for i, l in enumerate(lines):
    if "const setChipsHtml = ex.completedSets.map" in l:
        start_idx = i
    if start_idx is not None and "  }).join('');" in l and i > start_idx:
        end_idx = i
        break

if start_idx is not None and end_idx is not None:
    print(f"Substituindo linhas {start_idx+1} ate {end_idx+1}")
    new_code = """    // BOTÕES DE SÉRIE CONFORTÁVEIS E GRANDES PARA MARCAÇÃO DIRETA
    const setChipsHtml = ex.completedSets.map((done, sIdx) => `
      <button type="button" onclick="hudToggleSet(${idx}, ${sIdx})" class="flex-1 min-w-[76px] py-2.5 px-3 rounded-2xl border-2 text-xs font-black transition-all flex items-center justify-center gap-1.5 cursor-pointer active:scale-95 ${
        done
          ? 'bg-emerald-500 border-emerald-400 text-slate-950 shadow-md shadow-emerald-900/30'
          : 'bg-slate-800/90 border-slate-700 text-slate-300 hover:border-slate-500'
      }">
        <span class="text-sm font-black">${done ? '✓' : '○'}</span>
        <span>Série ${sIdx + 1}</span>
      </button>
    `).join('');

    return `
      <!-- CARD LIMPO DO EXERCÍCIO COM FOCO NA SÉRIE -->
      <div class="p-4 rounded-3xl bg-[#0c1628] border ${isExDone ? 'border-emerald-500/50 bg-emerald-950/20' : 'border-slate-800'} shadow-md space-y-3 transition-all">
        <div class="flex items-center justify-between gap-2">
          <div class="min-w-0 flex-1">
            <h5 class="font-black text-base ${isExDone ? 'text-emerald-300 line-through' : 'text-white'} leading-tight truncate">
              ${escapeHtml(ex.nome)}
            </h5>
            <div class="text-xs text-slate-400 font-medium mt-0.5">
              ${numSeries} séries × ${escapeHtml(ex.reps)} reps • <strong class="text-amber-300">${escapeHtml(ex.peso || 'Carga Livre')}</strong>
            </div>
          </div>

          <!-- Ajuste Rápido de Carga -->
          <div class="flex items-center gap-1 bg-slate-900 border border-slate-800 p-1 rounded-xl flex-shrink-0">
            <button type="button" onclick="hudAdjustWeight(${idx}, -2.5)" class="w-7 h-7 rounded-lg bg-slate-800 text-slate-300 font-black text-sm flex items-center justify-center cursor-pointer active:scale-95">-</button>
            <button type="button" onclick="hudPromptWeight(${idx})" class="px-2 text-xs font-black text-amber-300 hover:underline" title="Editar peso">${escapeHtml(ex.peso || 'Livre')}</button>
            <button type="button" onclick="hudAdjustWeight(${idx}, +2.5)" class="w-7 h-7 rounded-lg bg-slate-800 text-slate-300 font-black text-sm flex items-center justify-center cursor-pointer active:scale-95">+</button>
          </div>
        </div>

        <!-- MARCAÇÃO DIRETA DAS SÉRIES -->
        <div>
          <div class="text-[11px] text-slate-400 font-bold uppercase tracking-wider mb-1.5 flex items-center justify-between">
            <span>Marcar Séries:</span>
            <span class="text-emerald-400 font-black">${completedCount} de ${numSeries} feitas</span>
          </div>
          <div class="flex items-center gap-2 flex-wrap">
            ${setChipsHtml}
          </div>
        </div>

        <!-- CONTROLE: ADICIONAR / REMOVER SÉRIE -->
        <div class="pt-2 border-t border-slate-800/80 flex items-center justify-between text-xs">
          <div class="flex items-center gap-1.5">
            <button type="button" onclick="hudAddSet(${idx})" class="px-2.5 py-1 rounded-xl bg-slate-800 hover:bg-slate-700 text-teal-300 font-bold text-xs border border-teal-500/30 cursor-pointer active:scale-95">
              + Série
            </button>
            <button type="button" onclick="hudRemoveSet(${idx})" class="px-2.5 py-1 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-400 font-bold text-xs cursor-pointer active:scale-95" title="Remover última série">
              - Série
            </button>
          </div>

          <button type="button" onclick="hudToggleExerciseAll(${idx})" class="px-3 py-1 rounded-xl font-bold text-xs transition-all cursor-pointer active:scale-95 ${
            isExDone ? 'bg-emerald-600 text-white' : 'bg-slate-800 text-slate-300 hover:bg-slate-700'
          }">
            ${isExDone ? '✓ Concluído' : 'Concluir Tudo'}
          </button>
        </div>
      </div>
    `;
"""
    lines[start_idx:end_idx] = [new_code]
    with open(path, "w", encoding="utf-8") as f:
        f.writelines(lines)
    print("Atualizado com sucesso!")
else:
    print("Indices nao localizados!")
