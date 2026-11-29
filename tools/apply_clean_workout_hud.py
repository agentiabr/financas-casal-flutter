# -*- coding: utf-8 -*-
"""
Script para transformar a tela de treino ativa (modalAthleteWorkoutHUD)
em uma interface super clean com:
1. Tempo de treino GRANDÃO no topo (cronômetro gigante e fácil de ver de longe)
2. Cronômetro de descanso integrado e direto
3. Exercícios limpos com foco na MARCAÇÃO DE SÉRIES (botões confortáveis e fáceis de tocar)
4. Eliminação de poluição e ruído visual
"""

def apply_clean_workout_hud():
    path = "assets/index.html"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Alvo dos cards no topo do HUD (substitui cronometro pequeno + cards excessivos por Display Gigante Clean)
    old_hud_top_cards = """      <!-- CARD 1: CRONOMETRO PRINCIPAL DO TREINO (STOPWATCH) -->
      <div class="p-4 rounded-2xl bg-[#0d1527] border border-slate-800 shadow-lg relative overflow-hidden">
        <div class="flex items-center justify-between mb-1.5">
          <div class="flex items-center gap-2">
            <span class="w-2.5 h-2.5 rounded-full bg-emerald-500 animate-pulse"></span>
            <span class="text-[10px] font-black tracking-wider uppercase text-slate-400">Tempo de Treino</span>
          </div>
          <div class="flex items-center gap-1.5">
            <button type="button" onclick="toggleAthleteStopwatch()" id="hudBtnStopwatchToggle" class="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-[10px] font-bold text-slate-300 border border-slate-700 cursor-pointer active:scale-95 transition-all">
              ❚❚ Pausar
            </button>
            <button type="button" onclick="resetAthleteStopwatch()" class="px-2 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-[10px] font-bold text-slate-400 border border-slate-700 cursor-pointer active:scale-95 transition-all">
              ↺ Zerar
            </button>
          </div>
        </div>

        <div class="text-center py-1">
          <div id="hudStopwatchDisplay" class="font-mono font-black text-3xl sm:text-4xl text-emerald-400 tracking-wider">00:00:00</div>
          <div id="hudStopwatchStatus" class="text-[10px] font-semibold text-emerald-300/80 mt-0.5">● Treino ativo • Continue no foco!</div>
        </div>
      </div>

      <!-- CARD 2: TIMER DE DESCANSO ENTRE SERIES (REST TIMER ATLETA) -->
      <div id="hudRestTimerCard" class="p-3.5 rounded-2xl bg-[#0c1926] border border-teal-500/30 shadow-lg transition-all">
        <div class="flex items-center justify-between mb-2">
          <div class="flex items-center gap-1.5">
            <span class="text-sm">⏱️</span>
            <span class="text-xs font-black text-teal-300 tracking-wide uppercase">Descanso Entre Series</span>
          </div>
          <!-- Presets rapidos de descanso -->
          <div class="flex items-center gap-1">
            <button type="button" onclick="setAthleteRestPreset(30)" class="px-1.5 py-0.5 rounded-md text-[10px] font-bold bg-slate-800 text-slate-300 hover:bg-teal-900/60 cursor-pointer">30s</button>
            <button type="button" onclick="setAthleteRestPreset(45)" class="px-1.5 py-0.5 rounded-md text-[10px] font-bold bg-slate-800 text-slate-300 hover:bg-teal-900/60 cursor-pointer">45s</button>
            <button type="button" onclick="setAthleteRestPreset(60)" class="px-1.5 py-0.5 rounded-md text-[10px] font-bold bg-teal-800/80 text-teal-200 border border-teal-500/50 cursor-pointer">60s</button>
            <button type="button" onclick="setAthleteRestPreset(90)" class="px-1.5 py-0.5 rounded-md text-[10px] font-bold bg-slate-800 text-slate-300 hover:bg-teal-900/60 cursor-pointer">90s</button>
            <button type="button" onclick="setAthleteRestPreset(120)" class="px-1.5 py-0.5 rounded-md text-[10px] font-bold bg-slate-800 text-slate-300 hover:bg-teal-900/60 cursor-pointer">2m</button>
          </div>
        </div>

        <div class="flex items-center justify-between gap-3">
          <div class="flex items-center gap-2.5">
            <div id="hudRestTimerDisplay" class="font-mono font-black text-2xl text-teal-400">00:60</div>
            <div class="text-[10px] text-slate-400 leading-tight">
              <span id="hudRestTimerStatus">Pronto para iniciar</span><br>
              <span class="text-slate-500">Bip sonoro ao zerar 🔔</span>
            </div>
          </div>
          <div class="flex items-center gap-1.5">
            <button type="button" onclick="addAthleteRestTime(15)" class="px-2 py-1.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-white font-bold text-xs border border-slate-700 active:scale-95 cursor-pointer">
              +15s
            </button>
            <button type="button" onclick="toggleAthleteRestTimer()" id="hudBtnRestToggle" class="px-3 py-1.5 rounded-xl bg-teal-600 hover:bg-teal-500 text-white font-black text-xs shadow-md active:scale-95 cursor-pointer">
              ▶ Iniciar
            </button>
            <button type="button" onclick="skipAthleteRestTimer()" id="hudBtnRestSkip" class="hidden px-2 py-1.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 font-bold text-xs border border-slate-700 cursor-pointer">
              Pular
            </button>
          </div>
        </div>

        <!-- Barra de Progresso do Descanso -->
        <div class="w-full bg-slate-900 h-1.5 rounded-full overflow-hidden mt-2.5 border border-slate-800">
          <div id="hudRestProgressBar" class="bg-gradient-to-r from-teal-400 to-emerald-400 h-full w-full transition-all duration-300"></div>
        </div>
      </div>

      <!-- CARD 3: BARRA DE PROGRESSO DO TREINO -->
      <div class="p-3 rounded-2xl bg-[#0a1220] border border-slate-800 flex items-center justify-between gap-3 text-xs">
        <div class="flex-1">
          <div class="flex items-center justify-between mb-1 text-[11px]">
            <span class="font-bold text-slate-400">Progresso do Treino</span>
            <span id="hudProgressText" class="font-black text-emerald-400">0 de 0 concluidos (0%)</span>
          </div>
          <div class="w-full bg-slate-900 h-2 rounded-full overflow-hidden border border-slate-800">
            <div id="hudProgressBar" class="bg-gradient-to-r from-emerald-500 to-teal-400 h-full w-0 transition-all rounded-full"></div>
          </div>
        </div>
      </div>"""

    new_hud_top_cards = """      <!-- CRONÔMETRO GRANDÃO CLEAN NO TOPO (VISIBILIDADE IMEDIATA DE LONGE) -->
      <div class="p-5 sm:p-6 rounded-3xl bg-gradient-to-b from-[#0e1a30] to-[#080f1e] border-2 border-emerald-500/40 shadow-2xl relative overflow-hidden text-center">
        <div class="flex items-center justify-between mb-1">
          <div class="flex items-center gap-2">
            <span class="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse"></span>
            <span class="text-[10px] font-black tracking-widest uppercase text-emerald-300">TEMPO TOTAL DE TREINO</span>
          </div>
          <div class="flex items-center gap-1.5">
            <button type="button" onclick="toggleAthleteStopwatch()" id="hudBtnStopwatchToggle" class="px-3 py-1 rounded-xl bg-slate-800/90 hover:bg-slate-700 text-xs font-black text-slate-200 border border-slate-700 cursor-pointer active:scale-95 transition-all">
              ❚❚ Pausar
            </button>
            <button type="button" onclick="resetAthleteStopwatch()" class="px-2.5 py-1 rounded-xl bg-slate-800/80 hover:bg-slate-700 text-xs font-bold text-slate-400 border border-slate-700 cursor-pointer active:scale-95 transition-all" title="Zerar">
              ↺
            </button>
          </div>
        </div>

        <!-- NÚMERO DO TEMPO BEM GRANDÃO NA TELA -->
        <div class="py-2">
          <div id="hudStopwatchDisplay" class="font-mono font-black text-6xl sm:text-7xl text-emerald-400 tracking-tight drop-shadow-md select-none">
            00:00:00
          </div>
          <div id="hudStopwatchStatus" class="text-xs font-bold text-slate-400 mt-1">
            Treino ativo • Foco total
          </div>
        </div>

        <!-- BARRA COMPACTA INTEGRADA DE DESCANSO ENTRE SÉRIES -->
        <div id="hudRestTimerCard" class="mt-3 pt-3 border-t border-slate-800/80 flex items-center justify-between gap-3 text-left">
          <div class="flex items-center gap-2">
            <span class="text-base">⏱️</span>
            <div>
              <div class="text-[10px] font-bold text-slate-400 uppercase tracking-wider">Descanso Entre Séries</div>
              <div id="hudRestTimerDisplay" class="font-mono font-black text-lg text-teal-300">00:60</div>
            </div>
          </div>
          <div class="flex items-center gap-1.5">
            <button type="button" onclick="setAthleteRestPreset(45)" class="px-2 py-1 rounded-lg text-[10px] font-bold bg-slate-800 text-slate-300 hover:bg-teal-900/60 cursor-pointer">45s</button>
            <button type="button" onclick="setAthleteRestPreset(60)" class="px-2 py-1 rounded-lg text-[10px] font-bold bg-teal-900/80 text-teal-200 border border-teal-500/40 cursor-pointer">60s</button>
            <button type="button" onclick="setAthleteRestPreset(90)" class="px-2 py-1 rounded-lg text-[10px] font-bold bg-slate-800 text-slate-300 hover:bg-teal-900/60 cursor-pointer">90s</button>
            <button type="button" onclick="toggleAthleteRestTimer()" id="hudBtnRestToggle" class="px-3 py-1.5 rounded-xl bg-teal-600 hover:bg-teal-500 text-white font-black text-xs shadow-sm active:scale-95 cursor-pointer ml-1">
              ▶ Iniciar
            </button>
            <button type="button" onclick="skipAthleteRestTimer()" id="hudBtnRestSkip" class="hidden px-2 py-1.5 rounded-xl bg-slate-800 text-slate-300 font-bold text-xs cursor-pointer">
              Pular
            </button>
          </div>
        </div>
        <div class="w-full bg-slate-900 h-1 rounded-full overflow-hidden mt-2">
          <div id="hudRestProgressBar" class="bg-gradient-to-r from-teal-400 to-emerald-400 h-full w-full transition-all duration-300"></div>
        </div>

        <!-- PROGRESSO SIMPLES DO TREINO -->
        <div class="mt-3 flex items-center justify-between text-[11px] text-slate-400">
          <span>Progresso do Treino:</span>
          <span id="hudProgressText" class="font-black text-emerald-400">0 de 0 concluídos</span>
        </div>
      </div>"""

    if old_hud_top_cards in content:
        content = content.replace(old_hud_top_cards, new_hud_top_cards, 1)
        print("Cronômetro Grandão aplicado no topo do HUD!")
    else:
        print("Aviso: old_hud_top_cards não encontrado exatamente.")

    # 2. Simplificar o card do exercício (renderHudExercises) para ser SUPER LIMPO com foco em marcar série
    old_render_hud = """    const setChipsHtml = ex.completedSets.map((done, sIdx) => `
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

    new_render_hud = """    // BOTÕES DE SÉRIE MAIORES E MAIS ERGONÔMICOS
    const setChipsHtml = ex.completedSets.map((done, sIdx) => `
      <button type="button" onclick="hudToggleSet(${idx}, ${sIdx})" class="flex-1 min-w-[70px] py-2.5 px-3 rounded-2xl border-2 text-xs font-black transition-all flex items-center justify-center gap-1.5 cursor-pointer active:scale-95 ${
        done
          ? 'bg-emerald-500 border-emerald-400 text-slate-950 shadow-md shadow-emerald-900/30'
          : 'bg-slate-800/90 border-slate-700 text-slate-300 hover:border-slate-500'
      }">
        <span class="text-sm">${done ? '✓' : '○'}</span>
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
              ${numSeries} séries × ${escapeHtml(ex.reps)} reps • <strong>${escapeHtml(ex.peso || 'Carga Livre')}</strong>
            </div>
          </div>

          <!-- Ajuste Rápido de Carga -->
          <div class="flex items-center gap-1 bg-slate-900 border border-slate-800 p-1 rounded-xl flex-shrink-0">
            <button type="button" onclick="hudAdjustWeight(${idx}, -2.5)" class="w-7 h-7 rounded-lg bg-slate-800 text-slate-300 font-black text-sm flex items-center justify-center cursor-pointer active:scale-95">-</button>
            <button type="button" onclick="hudPromptWeight(${idx})" class="px-2 text-xs font-black text-amber-300 hover:underline" title="Editar peso">${escapeHtml(ex.peso || 'Livre')}</button>
            <button type="button" onclick="hudAdjustWeight(${idx}, +2.5)" class="w-7 h-7 rounded-lg bg-slate-800 text-slate-300 font-black text-sm flex items-center justify-center cursor-pointer active:scale-95">+</button>
          </div>
        </div>

        <!-- MARCAR AS SÉRIES (LIMPO, DIRETO, COM TOQUE CONFORTÁVEL) -->
        <div>
          <div class="text-[11px] text-slate-400 font-bold uppercase tracking-wider mb-1.5 flex items-center justify-between">
            <span>Marcar Séries:</span>
            <span class="text-emerald-400">${completedCount} de ${numSeries} feitas</span>
          </div>
          <div class="flex items-center gap-2 flex-wrap">
            ${setChipsHtml}
          </div>
        </div>

        <!-- CONTROLE RÁPIDO: ADICIONAR / REMOVER SÉRIE -->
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

    if old_render_hud in content:
        content = content.replace(old_render_hud, new_render_hud, 1)
        print("renderHudExercises limpo e focado nas séries aplicado com sucesso!")
    else:
        print("Aviso: old_render_hud não encontrado exatamente.")

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    print("assets/index.html atualizado!")

if __name__ == "__main__":
    apply_clean_workout_hud()
