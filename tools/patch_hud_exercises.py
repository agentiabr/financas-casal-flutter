# -*- coding: utf-8 -*-
path = "assets/index.html"
with open(path, "r", encoding="utf-8") as f:
    c = f.read()

target = """    const setChipsHtml = ex.completedSets.map((done, sIdx) => `
      <button type="button" onclick="hudToggleSet(${idx}, ${sIdx})" class="px-2.5 py-1.5 rounded-xl border text-xs font-black transition-all flex items-center gap-1 cursor-pointer active:scale-95 ${
        done
          ? 'bg-emerald-500/20 border-emerald-500/60 text-emerald-300 shadow-sm shadow-emerald-500/20'
          : 'bg-slate-800/80 border-slate-700 hover:border-slate-600 text-slate-400 hover:text-white'
      }">
        <span>${done ? '✓' : ''} Serie ${sIdx + 1}</span>
        ${done ? '<span class="text-[10px] text-emerald-400">ok</span>' : ''}
      </button>
    `).join('');

    return `
      <div class="p-3.5 rounded-2xl bg-[#0d1627] border ${isExDone ? 'border-emerald-500/40 bg-emerald-950/15' : 'border-slate-800'} shadow-md space-y-3 transition-all">
        <div class="flex items-start justify-between gap-2">
          <div>
            <div class="flex items-center gap-1.5 cursor-pointer" onclick="openAthleteScoreboard(window.currentFitnessRoutine || 'A', ${idx})" title="Abrir este exercício no Placar Gigante">
              <span class="text-sm">⚡</span>
              <h5 class="font-extrabold text-sm ${isExDone ? 'text-emerald-300 line-through' : 'text-white'} hover:underline">${escapeHtml(ex.nome)}</h5>
              <span class="text-[9px] bg-teal-900/80 text-teal-300 border border-teal-500/40 px-1.5 py-0.2 rounded-full font-bold">Placar ⤢</span>
            </div>
            <div class="text-[11px] text-slate-400 mt-0.5">
              ${numSeries} series × ${escapeHtml(ex.reps)} reps •
              <span class="font-bold ${isExDone ? 'text-emerald-400' : 'text-teal-300'}">${completedCount} de ${numSeries} concluidas</span>
            </div>
          </div>

          <!-- Ajuste Rapido de Carga / Peso -->
          <div class="flex items-center gap-1 bg-slate-900/90 border border-slate-700/80 p-1 rounded-xl">
            <button type="button" onclick="hudAdjustWeight(${idx}, -2.5)" class="w-6 h-6 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 font-black text-xs flex items-center justify-center cursor-pointer active:scale-95">-</button>
            <button type="button" onclick="hudPromptWeight(${idx})" class="px-2 py-0.5 text-xs font-black text-amber-300 cursor-pointer hover:underline" title="Toque para editar o peso">${escapeHtml(ex.peso || 'Livre')}</button>
            <button type="button" onclick="hudAdjustWeight(${idx}, +2.5)" class="w-6 h-6 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-300 font-black text-xs flex items-center justify-center cursor-pointer active:scale-95">+</button>
          </div>
        </div>

        <!-- Botoes de Series Interativas -->
        <div class="space-y-1.5">
          <div class="text-[10px] text-slate-400 font-bold uppercase tracking-wider flex items-center justify-between">
            <span>Marcar Series Realizadas:</span>
            <span class="text-teal-300/80">Toque para concluir & descansar</span>
          </div>
          <div class="flex items-center gap-1.5 flex-wrap">
            ${setChipsHtml}
          </div>
        </div>

        <!-- Controles do Exercicio: Aumentar Serie, Remover Serie e Concluir Tudo -->
        <div class="pt-2 border-t border-slate-800/80 flex items-center justify-between gap-2 text-xs">
          <div class="flex items-center gap-1.5">
            <button type="button" onclick="hudAddSet(${idx})" class="px-2 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-teal-300 border border-teal-500/30 text-[10px] font-bold flex items-center gap-1 cursor-pointer active:scale-95">
              <span>+ Serie</span>
            </button>
            <button type="button" onclick="hudRemoveSet(${idx})" class="px-2 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-400 text-[10px] font-bold cursor-pointer active:scale-95" title="Remover ultima serie">
              <span>- Serie</span>
            </button>
          </div>

          <button type="button" onclick="hudToggleExerciseAll(${idx})" class="px-2.5 py-1 rounded-lg font-bold text-[11px] transition-all flex items-center gap-1 cursor-pointer active:scale-95 ${
            isExDone
              ? 'bg-emerald-600/80 text-white hover:bg-emerald-600'
              : 'bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700'
          }">
            <span>${isExDone ? '✓ Concluido' : 'Concluir Tudo'}</span>
          </button>
        </div>
      </div>"""

replacement = """    // BOTÕES DE SÉRIE CONFORTÁVEIS E GRANDES PARA MARCAÇÃO DIRETA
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
      <!-- CARD LIMPO DO EXERCÍCIO -->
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

        <!-- MARCAÇÃO DE SÉRIES FOCADA E LIMPA -->
        <div>
          <div class="text-[11px] text-slate-400 font-bold uppercase tracking-wider mb-1.5 flex items-center justify-between">
            <span>Marcar Séries Realizadas:</span>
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
      </div>"""

if target in c:
    c = c.replace(target, replacement, 1)
    with open(path, "w", encoding="utf-8") as f:
        f.write(c)
    print("Sucesso! Card de exercício atualizado com marcação de série ergonômica.")
else:
    print("Erro: Target não encontrado.")
