# -*- coding: utf-8 -*-
import sys

def apply_whatsapp_clean_theme():
    path = "assets/index.html"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Custom CSS do WhatsApp Clean
    wa_css = """
    /* ============================================================== */
    /* TEMA WHATSAPP CLEAN PARA O CHAT DA FAMILIA                     */
    /* ============================================================== */
    .wa-chat-bg {
      background-color: #EFEAE2 !important;
      background-image: 
        radial-gradient(#d4cec4 1px, transparent 1px),
        radial-gradient(#d4cec4 1px, #EFEAE2 1px) !important;
      background-size: 24px 24px !important;
      background-position: 0 0, 12px 12px !important;
    }
    .wa-bubble-sent {
      background-color: #DCF8C6 !important;
      color: #111b21 !important;
      border: 1px solid #c3e6aa !important;
      border-radius: 18px 18px 4px 18px !important;
      box-shadow: 0 1px 2px rgba(11, 20, 26, 0.13) !important;
    }
    .wa-bubble-received {
      background-color: #FFFFFF !important;
      color: #111b21 !important;
      border: 1px solid #e2e8f0 !important;
      border-radius: 18px 18px 18px 4px !important;
      box-shadow: 0 1px 2px rgba(11, 20, 26, 0.13) !important;
    }
    .wa-bubble-badge-sent {
      color: #075E54 !important;
    }
    .wa-bubble-badge-recv {
      color: #128C7E !important;
    }
    .wa-input-pill {
      background-color: #FFFFFF !important;
      border: 1px solid #E2E8F0 !important;
      box-shadow: 0 1px 2px rgba(0,0,0,0.06) !important;
    }
    """

    if ".wa-chat-bg" not in content:
        # Inserir no primeiro <style>
        if "</style>" in content:
            content = content.replace("</style>", wa_css + "\n</style>", 1)
            print("CSS do WhatsApp adicionado com sucesso.")

    # 2. Ajuste do header e container de modalFamilyChat
    # Alvo 1: modalFamilyChat background
    old_modal_start = '<div id="modalFamilyChat" class="full-screen-page fixed inset-0 z-[120] hidden flex flex-col w-full h-full overflow-hidden select-none" style="background-color: #071933; background-image: var(--liquid-bg-ambient), var(--liquid-bg-gradient); background-size: cover;">'
    new_modal_start = '<div id="modalFamilyChat" class="full-screen-page fixed inset-0 z-[120] hidden flex flex-col w-full h-full overflow-hidden select-none bg-slate-900" style="background-color: #0c1e36;">'
    if old_modal_start in content:
        content = content.replace(old_modal_start, new_modal_start, 1)
        print("modalFamilyChat header/bg atualizado.")
    else:
        print("Aviso: old_modal_start não encontrado exatamente.")

    # Alvo 2: chatMessagesFeed background para wa-chat-bg
    old_feed = '<div id="chatMessagesFeed" class="flex-1 p-4 space-y-3 overflow-y-auto bg-slate-50 dark:bg-slate-950">'
    new_feed = '<div id="chatMessagesFeed" class="flex-1 p-4 space-y-3 overflow-y-auto wa-chat-bg">'
    if old_feed in content:
        content = content.replace(old_feed, new_feed, 1)
        print("chatMessagesFeed com fundo WhatsApp aplicado.")
    else:
        print("Aviso: old_feed não encontrado exatamente.")

    # Alvo 3: chatInputFooter background e botão enviar verde WhatsApp (#25D366)
    old_footer = '<div id="chatInputFooter" class="bg-white dark:bg-slate-900 border-t border-slate-200 dark:border-slate-800 px-3 py-2.5 sm:px-4 sm:py-3 flex-shrink-0 pb-safe">'
    new_footer = '<div id="chatInputFooter" class="bg-[#F0F2F5] border-t border-slate-300/80 px-3 py-2.5 sm:px-4 sm:py-3 flex-shrink-0 pb-safe">'
    if old_footer in content:
        content = content.replace(old_footer, new_footer, 1)
        print("chatInputFooter atualizado para WhatsApp.")
    else:
        print("Aviso: old_footer não encontrado exatamente.")

    old_input_div = '<div class="flex-1 flex items-center bg-slate-100 dark:bg-slate-800 rounded-full pl-4 pr-2 py-1 border border-slate-200 dark:border-slate-700 focus-within:ring-2 focus-within:ring-blue-500 transition-all shadow-2xs gap-1.5">'
    new_input_div = '<div class="flex-1 flex items-center bg-white rounded-full pl-4 pr-2 py-1 border border-slate-200 focus-within:ring-2 focus-within:ring-emerald-500 transition-all shadow-sm gap-1.5">'
    if old_input_div in content:
        content = content.replace(old_input_div, new_input_div, 1)
        print("input div atualizado para pill branca limpa.")
    else:
        print("Aviso: old_input_div não encontrado exatamente.")

    old_send_btn = '<button type="submit" id="btnChatSendMsg" class="w-10 h-10 rounded-full bg-blue-600 hover:bg-blue-500 active:scale-95 text-white flex items-center justify-center transition-all shadow-md cursor-pointer flex-shrink-0 border border-blue-500/40" title="Enviar mensagem">'
    new_send_btn = '<button type="submit" id="btnChatSendMsg" class="w-10 h-10 rounded-full bg-[#25D366] hover:bg-[#20bd5a] active:scale-95 text-white flex items-center justify-center transition-all shadow-md cursor-pointer flex-shrink-0 border border-emerald-500/30" title="Enviar mensagem">'
    if old_send_btn in content:
        content = content.replace(old_send_btn, new_send_btn, 1)
        print("btnChatSendMsg atualizado com o verde oficial do WhatsApp.")
    else:
        print("Aviso: old_send_btn não encontrado exatamente.")

    # Alvo 4: Balões de mensagem em renderCleanChatStream()
    # Procurar o bloco onde isRodrigo / isMarcia definem bubbleBg
    target_bubble_code = """        if (isRodrigo) {
          alignCls = 'justify-end';
          bubbleBg = 'bg-white dark:bg-slate-800 text-slate-800 dark:text-slate-100 rounded-2xl rounded-tr-xs shadow-xs border border-slate-200 dark:border-slate-700';
          badgeHtml = '<span class="inline-flex items-center gap-1 font-bold text-slate-700 dark:text-slate-300">👨 Rodrigo</span>';
        } else if (isMarcia) {
          alignCls = 'justify-start';
          bubbleBg = 'bg-slate-100 dark:bg-slate-850 text-slate-800 dark:text-slate-200 rounded-2xl rounded-tl-xs shadow-2xs border border-slate-200/80 dark:border-slate-700/80';
          badgeHtml = '<span class="inline-flex items-center gap-1 font-bold text-slate-700 dark:text-slate-300">👩 Márcia</span>';
        } else {
          alignCls = 'justify-start';
          bubbleBg = 'bg-slate-50 dark:bg-slate-900 text-slate-700 dark:text-slate-300 rounded-2xl border border-slate-200 dark:border-slate-800 shadow-2xs';
          const avatarIcon = m.avatar || '👤';
          badgeHtml = `<span class="inline-flex items-center gap-1 font-bold text-slate-600 dark:text-slate-400">${avatarIcon} ${escapeHtml(senderName)}</span>`;
        }"""

    new_bubble_code = """        if (m.isMe || isRodrigo) {
          alignCls = 'justify-end';
          bubbleBg = 'wa-bubble-sent';
          badgeHtml = '<span class="inline-flex items-center gap-1 font-extrabold text-[11px] wa-bubble-badge-sent">👨 ' + escapeHtml(senderName) + '</span>';
        } else if (isMarcia) {
          alignCls = 'justify-start';
          bubbleBg = 'wa-bubble-received';
          badgeHtml = '<span class="inline-flex items-center gap-1 font-extrabold text-[11px] wa-bubble-badge-recv">👩 Márcia</span>';
        } else {
          alignCls = 'justify-start';
          bubbleBg = 'wa-bubble-received';
          const avatarIcon = m.avatar || '👤';
          badgeHtml = `<span class="inline-flex items-center gap-1 font-extrabold text-[11px] wa-bubble-badge-recv">${avatarIcon} ${escapeHtml(senderName)}</span>`;
        }"""

    if target_bubble_code in content:
        content = content.replace(target_bubble_code, new_bubble_code, 1)
        print("Balões WhatsApp (verde claro enviado, branco recebido) aplicados com sucesso!")
    else:
        print("Aviso: target_bubble_code não encontrado exatamente.")

    # Alvo 5: Barra de abas [ Conversar ] vs [ Lista de Compras ] no estilo WhatsApp
    old_tabs_code = """        if (tab === 'conversa') {
        if (feedMessages) feedMessages.classList.remove('hidden');
        if (feedShopping) feedShopping.classList.add('hidden');
        if (btnConversa) {
          btnConversa.className = 'flex-1 py-1.5 px-3 rounded-xl font-bold text-xs flex items-center justify-center gap-1.5 transition-all bg-blue-600 text-white shadow-xs relative cursor-pointer active:scale-98';
        }
        if (btnLista) {
          btnLista.className = 'flex-1 py-1.5 px-3 rounded-xl font-bold text-xs flex items-center justify-center gap-1.5 transition-all bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300 hover:bg-slate-200 cursor-pointer active:scale-98';
        }"""

    new_tabs_code = """        if (tab === 'conversa') {
        if (feedMessages) feedMessages.classList.remove('hidden');
        if (feedShopping) feedShopping.classList.add('hidden');
        if (btnConversa) {
          btnConversa.className = 'flex-1 py-1.5 px-3 rounded-xl font-black text-xs flex items-center justify-center gap-1.5 transition-all bg-[#075E54] text-white shadow-xs relative cursor-pointer active:scale-98';
        }
        if (btnLista) {
          btnLista.className = 'flex-1 py-1.5 px-3 rounded-xl font-bold text-xs flex items-center justify-center gap-1.5 transition-all bg-slate-100 text-slate-700 hover:bg-slate-200 cursor-pointer active:scale-98';
        }"""

    if old_tabs_code in content:
        content = content.replace(old_tabs_code, new_tabs_code, 1)
        print("switchChatViewTab atualizado com verde WhatsApp.")
    else:
        print("Aviso: old_tabs_code não encontrado exatamente.")

    # Alvo 6: Botão de Conversar no HTML inicial das abas
    old_btn_conversa_html = '<button type="button" id="btnChatTabConversa" onclick="switchChatViewTab(\'conversa\')" class="flex-1 py-1.5 px-3 rounded-xl font-bold text-xs flex items-center justify-center gap-1.5 transition-all bg-blue-600 text-white shadow-xs relative cursor-pointer active:scale-98">'
    new_btn_conversa_html = '<button type="button" id="btnChatTabConversa" onclick="switchChatViewTab(\'conversa\')" class="flex-1 py-1.5 px-3 rounded-xl font-black text-xs flex items-center justify-center gap-1.5 transition-all bg-[#075E54] text-white shadow-xs relative cursor-pointer active:scale-98">'
    if old_btn_conversa_html in content:
        content = content.replace(old_btn_conversa_html, new_btn_conversa_html, 1)
        print("btnChatTabConversa HTML inicial atualizado.")

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    print("assets/index.html gravado com sucesso!")

if __name__ == "__main__":
    apply_whatsapp_clean_theme()
