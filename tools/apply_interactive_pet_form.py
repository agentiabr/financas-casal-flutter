# -*- coding: utf-8 -*-
"""
Script para transformar o cadastro de Pet em uma experiência interativa,
com chips clicáveis com ícones, opção 'Outro' que abre campo para digitar qualquer espécie,
e sugestões rápidas de raça/porte.
"""
import sys

def apply_interactive_pet_form():
    path = "assets/index.html"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. HTML NOVO DO BLOCO DE ESPÉCIE & RAÇA
    old_html_block = """        <div class="grid grid-cols-2 gap-2">
          <div>
            <label class="block text-[11px] font-bold text-slate-700 dark:text-slate-300 mb-1">Espécie *</label>
            <select id="inputPetEspecie" onchange="updatePetFormPhotoUI()" class="w-full px-2.5 py-2 text-xs rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-300 dark:border-slate-700 text-slate-900 dark:text-white font-bold focus:outline-none focus:border-amber-500">
              <option value="Cachorro">🐶 Cachorro</option>
              <option value="Gato">🐱 Gato</option>
              <option value="Furão">🦡 Furão / Ferret</option>
              <option value="Pássaro">🦜 Pássaro</option>
              <option value="Outro">🐰 Coelho / Outro</option>
            </select>
          </div>
          <div>
            <label class="block text-[11px] font-bold text-slate-700 dark:text-slate-300 mb-1">Raça / Pelagem</label>
            <input type="text" id="inputPetRaca" placeholder="Ex: Siamês, SRD, Golden..." class="w-full px-3 py-2 text-xs rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-300 dark:border-slate-700 text-slate-900 dark:text-white focus:outline-none focus:border-amber-500">
          </div>
        </div>"""

    new_html_block = """        <!-- SELETOR INTERATIVO DE ESPÉCIE (CHIPS RÁPIDOS + OUTRO CUSTOMIZADO) -->
        <div>
          <label class="block text-[11px] font-extrabold text-slate-700 dark:text-slate-300 mb-1.5 flex items-center justify-between">
            <span>Qual é a Espécie? *</span>
            <span class="text-[10px] text-amber-600 dark:text-amber-400 font-bold" id="badgeEspecieSelected">🐶 Cachorro</span>
          </label>
          <input type="hidden" id="inputPetEspecie" value="Cachorro">
          <div class="grid grid-cols-3 gap-1.5" id="petSpeciesChipsGrid">
            <button type="button" onclick="selectPetSpeciesInteractive('Cachorro', '🐶', this)" class="pet-species-chip active-chip py-2 px-1.5 rounded-2xl border-2 border-amber-500 bg-amber-50 dark:bg-amber-950/40 text-slate-900 dark:text-white flex flex-col items-center justify-center gap-0.5 text-[11px] font-black transition-all active:scale-95 cursor-pointer shadow-2xs">
              <span class="text-lg">🐶</span>
              <span>Cachorro</span>
            </button>
            <button type="button" onclick="selectPetSpeciesInteractive('Gato', '🐱', this)" class="pet-species-chip py-2 px-1.5 rounded-2xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 text-slate-700 dark:text-slate-300 flex flex-col items-center justify-center gap-0.5 text-[11px] font-bold transition-all hover:bg-slate-100 active:scale-95 cursor-pointer">
              <span class="text-lg">🐱</span>
              <span>Gato</span>
            </button>
            <button type="button" onclick="selectPetSpeciesInteractive('Pássaro', '🦜', this)" class="pet-species-chip py-2 px-1.5 rounded-2xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 text-slate-700 dark:text-slate-300 flex flex-col items-center justify-center gap-0.5 text-[11px] font-bold transition-all hover:bg-slate-100 active:scale-95 cursor-pointer">
              <span class="text-lg">🦜</span>
              <span>Pássaro</span>
            </button>
            <button type="button" onclick="selectPetSpeciesInteractive('Furão', '🦡', this)" class="pet-species-chip py-2 px-1.5 rounded-2xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 text-slate-700 dark:text-slate-300 flex flex-col items-center justify-center gap-0.5 text-[11px] font-bold transition-all hover:bg-slate-100 active:scale-95 cursor-pointer">
              <span class="text-lg">🦡</span>
              <span>Furão</span>
            </button>
            <button type="button" onclick="selectPetSpeciesInteractive('Coelho', '🐰', this)" class="pet-species-chip py-2 px-1.5 rounded-2xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 text-slate-700 dark:text-slate-300 flex flex-col items-center justify-center gap-0.5 text-[11px] font-bold transition-all hover:bg-slate-100 active:scale-95 cursor-pointer">
              <span class="text-lg">🐰</span>
              <span>Coelho</span>
            </button>
            <button type="button" onclick="selectPetSpeciesInteractive('Outro', '✨', this)" class="pet-species-chip py-2 px-1.5 rounded-2xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 text-slate-700 dark:text-slate-300 flex flex-col items-center justify-center gap-0.5 text-[11px] font-bold transition-all hover:bg-slate-100 active:scale-95 cursor-pointer">
              <span class="text-lg">✨</span>
              <span>Outro...</span>
            </button>
          </div>

          <!-- CAMPO ADICIONAL QUANDO 'OUTRO' FOR ESCOLHIDO -->
          <div id="boxCustomPetEspecie" class="hidden mt-2 p-2.5 rounded-2xl bg-amber-50/70 dark:bg-amber-950/30 border border-amber-300/80 dark:border-amber-700/60 animate-fade-in">
            <label class="block text-[10px] font-extrabold text-amber-900 dark:text-amber-200 uppercase tracking-wide mb-1">
              Digite a espécie ou tipo do seu bichinho:
            </label>
            <div class="flex items-center gap-1.5">
              <input type="text" id="inputCustomPetEspecie" oninput="onCustomPetEspecieInput(this.value)" placeholder="Ex: Hamster, Tartaruga, Porquinho da Índia, Peixe, Chinchila..." class="flex-1 px-3 py-1.5 text-xs rounded-xl bg-white dark:bg-slate-900 border border-amber-300 dark:border-amber-700 text-slate-900 dark:text-white font-bold focus:outline-none focus:ring-2 focus:ring-amber-500">
            </div>
            <!-- Sugestões rápidas de espécies alternativas com 1 clique -->
            <div class="flex items-center gap-1 flex-wrap mt-1.5">
              <span class="text-[9px] text-amber-700/80 dark:text-amber-300/80 font-bold mr-0.5">Sugestões:</span>
              <button type="button" onclick="setCustomPetEspecieFast('Hamster', '🐹')" class="px-2 py-0.5 rounded-lg bg-white dark:bg-slate-900 text-slate-700 dark:text-slate-200 text-[10px] font-bold border border-amber-200 dark:border-amber-800 cursor-pointer">🐹 Hamster</button>
              <button type="button" onclick="setCustomPetEspecieFast('Tartaruga', '🐢')" class="px-2 py-0.5 rounded-lg bg-white dark:bg-slate-900 text-slate-700 dark:text-slate-200 text-[10px] font-bold border border-amber-200 dark:border-amber-800 cursor-pointer">🐢 Tartaruga</button>
              <button type="button" onclick="setCustomPetEspecieFast('Peixe', '🐠')" class="px-2 py-0.5 rounded-lg bg-white dark:bg-slate-900 text-slate-700 dark:text-slate-200 text-[10px] font-bold border border-amber-200 dark:border-amber-800 cursor-pointer">🐠 Peixe</button>
              <button type="button" onclick="setCustomPetEspecieFast('Porquinho da Índia', '🐹')" class="px-2 py-0.5 rounded-lg bg-white dark:bg-slate-900 text-slate-700 dark:text-slate-200 text-[10px] font-bold border border-amber-200 dark:border-amber-800 cursor-pointer">Porquinho da Índia</button>
            </div>
          </div>
        </div>

        <div>
          <label class="block text-[11px] font-bold text-slate-700 dark:text-slate-300 mb-1">Raça / Pelagem</label>
          <input type="text" id="inputPetRaca" placeholder="Ex: Siamês, SRD, Golden, Angorá..." class="w-full px-3 py-2 text-xs rounded-xl bg-slate-50 dark:bg-slate-800 border border-slate-300 dark:border-slate-700 text-slate-900 dark:text-white focus:outline-none focus:border-amber-500">
          <div class="flex items-center gap-1 flex-wrap mt-1" id="petRacaShortcuts">
            <button type="button" onclick="document.getElementById('inputPetRaca').value='SRD (Sem Raça Definida)'" class="px-2 py-0.5 rounded-lg bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 dark:hover:bg-slate-700 text-slate-600 dark:text-slate-300 text-[10px] font-medium border border-slate-200 dark:border-slate-700 cursor-pointer">🐾 SRD (Vira-lata)</button>
            <button type="button" onclick="document.getElementById('inputPetRaca').value='Porte Pequeno'" class="px-2 py-0.5 rounded-lg bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 dark:hover:bg-slate-700 text-slate-600 dark:text-slate-300 text-[10px] font-medium border border-slate-200 dark:border-slate-700 cursor-pointer">Porte P</button>
            <button type="button" onclick="document.getElementById('inputPetRaca').value='Porte Médio'" class="px-2 py-0.5 rounded-lg bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 dark:hover:bg-slate-700 text-slate-600 dark:text-slate-300 text-[10px] font-medium border border-slate-200 dark:border-slate-700 cursor-pointer">Porte M</button>
            <button type="button" onclick="document.getElementById('inputPetRaca').value='Porte Grande'" class="px-2 py-0.5 rounded-lg bg-slate-100 hover:bg-slate-200 dark:bg-slate-800 dark:hover:bg-slate-700 text-slate-600 dark:text-slate-300 text-[10px] font-medium border border-slate-200 dark:border-slate-700 cursor-pointer">Porte G</button>
          </div>
        </div>"""

    if old_html_block in content:
        content = content.replace(old_html_block, new_html_block, 1)
        print("HTML do modal de Pet atualizado com seletor interativo!")
    else:
        print("Aviso: old_html_block não encontrado exatamente no HTML.")

    # 2. FUNÇÕES JAVASCRIPT AUXILIARES E ATUALIZAÇÃO DE openAddPetModal & handleSavePetForm
    js_aux_functions = """
    // ==============================================================================
    // SELETOR INTERATIVO DE ESPÉCIE & OUTROS NOMES DE PETS
    // ==============================================================================
    window.selectPetSpeciesInteractive = function(speciesName, emoji, btnEl) {
      const hiddenInput = document.getElementById('inputPetEspecie');
      const badge = document.getElementById('badgeEspecieSelected');
      const boxCustom = document.getElementById('boxCustomPetEspecie');
      const inputCustom = document.getElementById('inputCustomPetEspecie');

      // Atualiza visual dos chips
      const chips = document.querySelectorAll('.pet-species-chip');
      chips.forEach(c => {
        c.className = 'pet-species-chip py-2 px-1.5 rounded-2xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 text-slate-700 dark:text-slate-300 flex flex-col items-center justify-center gap-0.5 text-[11px] font-bold transition-all hover:bg-slate-100 active:scale-95 cursor-pointer';
      });

      if (btnEl) {
        btnEl.className = 'pet-species-chip active-chip py-2 px-1.5 rounded-2xl border-2 border-amber-500 bg-amber-50 dark:bg-amber-950/40 text-slate-900 dark:text-white flex flex-col items-center justify-center gap-0.5 text-[11px] font-black transition-all active:scale-95 cursor-pointer shadow-2xs';
      }

      if (speciesName === 'Outro') {
        if (boxCustom) boxCustom.classList.remove('hidden');
        const customVal = inputCustom ? inputCustom.value.trim() : '';
        const finalVal = customVal || 'Outro';
        if (hiddenInput) hiddenInput.value = finalVal;
        if (badge) badge.textContent = `✨ ${finalVal}`;
        if (inputCustom && !inputCustom.value) {
          inputCustom.focus();
        }
      } else {
        if (boxCustom) boxCustom.classList.add('hidden');
        if (hiddenInput) hiddenInput.value = speciesName;
        if (badge) badge.textContent = `${emoji} ${speciesName}`;
      }

      if (typeof updatePetFormPhotoUI === 'function') {
        updatePetFormPhotoUI();
      }
    };

    window.onCustomPetEspecieInput = function(val) {
      const hiddenInput = document.getElementById('inputPetEspecie');
      const badge = document.getElementById('badgeEspecieSelected');
      const cleanVal = (val || '').trim();
      const finalVal = cleanVal || 'Outro';
      if (hiddenInput) hiddenInput.value = finalVal;
      if (badge) badge.textContent = `✨ ${finalVal}`;
      if (typeof updatePetFormPhotoUI === 'function') {
        updatePetFormPhotoUI();
      }
    };

    window.setCustomPetEspecieFast = function(name, emoji) {
      const inputCustom = document.getElementById('inputCustomPetEspecie');
      if (inputCustom) inputCustom.value = name;
      window.onCustomPetEspecieInput(name);
    };
    """

    # Injeta js_aux_functions antes de openAddPetModal
    if "window.selectPetSpeciesInteractive" not in content:
        target_marker = "function openAddPetModal(petToEdit) {"
        if target_marker in content:
            content = content.replace(target_marker, js_aux_functions + "\n    " + target_marker, 1)
            print("Funções interativas JS injetadas com sucesso!")

    # 3. Atualizar updatePetFormPhotoUI para reconhecer espécies customizadas
    old_photo_ui = """    function updatePetFormPhotoUI() {
      const img = document.getElementById('formPetPhotoImg');
      const emoji = document.getElementById('formPetPhotoEmoji');
      const removeBtn = document.getElementById('formPetPhotoRemoveBtn');
      const btnText = document.getElementById('formPetPhotoBtnText');
      const especie = document.getElementById('inputPetEspecie')?.value || 'Cachorro';
      const defaultEmoji = especie === 'Gato' ? '🐱' : (especie === 'Pássaro' ? '🦜' : (especie === 'Outro' ? '🐰' : '🐶'));"""

    new_photo_ui = """    function updatePetFormPhotoUI() {
      const img = document.getElementById('formPetPhotoImg');
      const emoji = document.getElementById('formPetPhotoEmoji');
      const removeBtn = document.getElementById('formPetPhotoRemoveBtn');
      const btnText = document.getElementById('formPetPhotoBtnText');
      const especie = document.getElementById('inputPetEspecie')?.value || 'Cachorro';
      const espLower = especie.toLowerCase();
      let defaultEmoji = '🐾';
      if (espLower.includes('cachorro') || espLower.includes('cão') || espLower.includes('dog')) defaultEmoji = '🐶';
      else if (espLower.includes('gato') || espLower.includes('felino') || espLower.includes('cat')) defaultEmoji = '🐱';
      else if (espLower.includes('pássaro') || espLower.includes('passaro') || espLower.includes('ave') || espLower.includes('calopsita') || espLower.includes('papagaio')) defaultEmoji = '🦜';
      else if (espLower.includes('furão') || espLower.includes('furao') || espLower.includes('ferret')) defaultEmoji = '🦡';
      else if (espLower.includes('coelho')) defaultEmoji = '🐰';
      else if (espLower.includes('hamster') || espLower.includes('porquinho')) defaultEmoji = '🐹';
      else if (espLower.includes('tartaruga') || espLower.includes('jabuti')) defaultEmoji = '🐢';
      else if (espLower.includes('peixe')) defaultEmoji = '🐠';
      else defaultEmoji = '✨';"""

    if old_photo_ui in content:
        content = content.replace(old_photo_ui, new_photo_ui, 1)
        print("updatePetFormPhotoUI atualizado com suporte inteligente a múltiplos animais!")
    else:
        print("Aviso: old_photo_ui não encontrado exatamente.")

    # 4. Atualizar openAddPetModal para selecionar o chip correto e carregar espécie customizada se for edição
    old_open_add_pet = """      if (petToEdit) {
        if (title) title.textContent = `Editar Pet: ${petToEdit.nome}`;
        if (idInput) idInput.value = petToEdit.id;
        if (nomeInput) nomeInput.value = petToEdit.nome || '';
        if (especieSelect) especieSelect.value = petToEdit.especie || 'Cachorro';
        if (racaInput) racaInput.value = petToEdit.raca || '';
        if (idadeInput) idadeInput.value = petToEdit.idade || '';
        if (pesoInput) pesoInput.value = petToEdit.peso || '';
        if (planoInput) planoInput.value = petToEdit.plano || '';
        if (microchipInput) microchipInput.value = petToEdit.microchip || '';
        window._petFormPhotoData = petToEdit.foto || '';
        if (deleteBtn) {
          deleteBtn.classList.toggle('hidden', pets.length <= 1);
        }
      } else {
        if (title) title.textContent = 'Cadastrar Novo Pet da Família';
        if (idInput) idInput.value = '';
        if (nomeInput) nomeInput.value = '';
        if (especieSelect) especieSelect.value = 'Cachorro';
        if (racaInput) racaInput.value = '';
        if (idadeInput) idadeInput.value = '';
        if (pesoInput) pesoInput.value = '';
        if (planoInput) planoInput.value = '';
        if (microchipInput) microchipInput.value = '';
        window._petFormPhotoData = '';
        if (deleteBtn) deleteBtn.classList.add('hidden');
      }"""

    new_open_add_pet = """      const boxCustom = document.getElementById('boxCustomPetEspecie');
      const inputCustom = document.getElementById('inputCustomPetEspecie');
      const badge = document.getElementById('badgeEspecieSelected');

      if (petToEdit) {
        if (title) title.textContent = `Editar Pet: ${petToEdit.nome}`;
        if (idInput) idInput.value = petToEdit.id;
        if (nomeInput) nomeInput.value = petToEdit.nome || '';
        if (racaInput) racaInput.value = petToEdit.raca || '';
        if (idadeInput) idadeInput.value = petToEdit.idade || '';
        if (pesoInput) pesoInput.value = petToEdit.peso || '';
        if (planoInput) planoInput.value = petToEdit.plano || '';
        if (microchipInput) microchipInput.value = petToEdit.microchip || '';
        window._petFormPhotoData = petToEdit.foto || '';
        if (deleteBtn) {
          deleteBtn.classList.toggle('hidden', pets.length <= 1);
        }

        const standard = ['Cachorro', 'Gato', 'Pássaro', 'Furão', 'Coelho'];
        const esp = petToEdit.especie || 'Cachorro';
        if (especieSelect) especieSelect.value = esp;

        if (standard.includes(esp)) {
          if (boxCustom) boxCustom.classList.add('hidden');
          if (inputCustom) inputCustom.value = '';
          const chipBtns = document.querySelectorAll('.pet-species-chip');
          chipBtns.forEach(btn => {
            if (btn.textContent.includes(esp)) {
              btn.className = 'pet-species-chip active-chip py-2 px-1.5 rounded-2xl border-2 border-amber-500 bg-amber-50 dark:bg-amber-950/40 text-slate-900 dark:text-white flex flex-col items-center justify-center gap-0.5 text-[11px] font-black transition-all active:scale-95 cursor-pointer shadow-2xs';
            } else {
              btn.className = 'pet-species-chip py-2 px-1.5 rounded-2xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 text-slate-700 dark:text-slate-300 flex flex-col items-center justify-center gap-0.5 text-[11px] font-bold transition-all hover:bg-slate-100 active:scale-95 cursor-pointer';
            }
          });
          if (badge) badge.textContent = `${petToEdit.emoji || '🐾'} ${esp}`;
        } else {
          // Espécie customizada
          if (boxCustom) boxCustom.classList.remove('hidden');
          if (inputCustom) inputCustom.value = esp;
          const chipBtns = document.querySelectorAll('.pet-species-chip');
          chipBtns.forEach(btn => {
            if (btn.textContent.includes('Outro')) {
              btn.className = 'pet-species-chip active-chip py-2 px-1.5 rounded-2xl border-2 border-amber-500 bg-amber-50 dark:bg-amber-950/40 text-slate-900 dark:text-white flex flex-col items-center justify-center gap-0.5 text-[11px] font-black transition-all active:scale-95 cursor-pointer shadow-2xs';
            } else {
              btn.className = 'pet-species-chip py-2 px-1.5 rounded-2xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 text-slate-700 dark:text-slate-300 flex flex-col items-center justify-center gap-0.5 text-[11px] font-bold transition-all hover:bg-slate-100 active:scale-95 cursor-pointer';
            }
          });
          if (badge) badge.textContent = `✨ ${esp}`;
        }
      } else {
        if (title) title.textContent = 'Cadastrar Novo Pet da Família';
        if (idInput) idInput.value = '';
        if (nomeInput) nomeInput.value = '';
        if (especieSelect) especieSelect.value = 'Cachorro';
        if (racaInput) racaInput.value = '';
        if (idadeInput) idadeInput.value = '';
        if (pesoInput) pesoInput.value = '';
        if (planoInput) planoInput.value = '';
        if (microchipInput) microchipInput.value = '';
        window._petFormPhotoData = '';
        if (deleteBtn) deleteBtn.classList.add('hidden');
        if (boxCustom) boxCustom.classList.add('hidden');
        if (inputCustom) inputCustom.value = '';
        if (badge) badge.textContent = '🐶 Cachorro';

        const chipBtns = document.querySelectorAll('.pet-species-chip');
        chipBtns.forEach(btn => {
          if (btn.textContent.includes('Cachorro')) {
            btn.className = 'pet-species-chip active-chip py-2 px-1.5 rounded-2xl border-2 border-amber-500 bg-amber-50 dark:bg-amber-950/40 text-slate-900 dark:text-white flex flex-col items-center justify-center gap-0.5 text-[11px] font-black transition-all active:scale-95 cursor-pointer shadow-2xs';
          } else {
            btn.className = 'pet-species-chip py-2 px-1.5 rounded-2xl border border-slate-200 dark:border-slate-700 bg-slate-50 dark:bg-slate-800 text-slate-700 dark:text-slate-300 flex flex-col items-center justify-center gap-0.5 text-[11px] font-bold transition-all hover:bg-slate-100 active:scale-95 cursor-pointer';
          }
        });
      }"""

    if old_open_add_pet in content:
        content = content.replace(old_open_add_pet, new_open_add_pet, 1)
        print("openAddPetModal atualizado para sincronizar chips e customizações!")
    else:
        print("Aviso: old_open_add_pet não encontrado exatamente.")

    # 5. Atualizar handleSavePetForm para associar emoji correto inclusive a espécies personalizadas
    old_save_emoji = """      const emojiMap = {
        'Cachorro': '🐶',
        'Gato': '🐱',
        'Furão': '🦡',
        'Pássaro': '🦜',
        'Outro': '🐰'
      };
      const emoji = emojiMap[especie] || '🐾';"""

    new_save_emoji = """      const espLower = especie.toLowerCase();
      let emoji = '🐾';
      if (espLower.includes('cachorro') || espLower.includes('cão') || espLower.includes('dog')) emoji = '🐶';
      else if (espLower.includes('gato') || espLower.includes('felino') || espLower.includes('cat')) emoji = '🐱';
      else if (espLower.includes('pássaro') || espLower.includes('passaro') || espLower.includes('ave') || espLower.includes('calopsita') || espLower.includes('papagaio')) emoji = '🦜';
      else if (espLower.includes('furão') || espLower.includes('furao') || espLower.includes('ferret')) emoji = '🦡';
      else if (espLower.includes('coelho')) emoji = '🐰';
      else if (espLower.includes('hamster') || espLower.includes('porquinho')) emoji = '🐹';
      else if (espLower.includes('tartaruga') || espLower.includes('jabuti')) emoji = '🐢';
      else if (espLower.includes('peixe')) emoji = '🐠';
      else emoji = '✨';"""

    if old_save_emoji in content:
        content = content.replace(old_save_emoji, new_save_emoji, 1)
        print("handleSavePetForm atualizado com detecção avançada de emojis para novas espécies!")
    else:
        print("Aviso: old_save_emoji não encontrado exatamente.")

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    print("Todas as alterações interativas foram gravadas com sucesso no index.html!")

if __name__ == "__main__":
    apply_interactive_pet_form()
