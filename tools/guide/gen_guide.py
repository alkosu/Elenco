# -*- coding: utf-8 -*-
"""Генератор guide.html — визуальная инструкция Elenco на трёх языках.
Макеты экранов нарисованы HTML/CSS в стиле приложения, подписи берутся из тех же строк, что в интерфейсе.
Запуск: python3 gen_guide.py <путь к guide.html>
"""
import sys, html, random

def esc(s):
    return html.escape(s, quote=True)

RED, BLUE, GREEN = '#b6473f', '#3e6c9e', '#4c7a52'

# ---------- Подписи интерфейса (как в приложении) и пример сцены ----------
UI = {
 'en': dict(eyebrow='Rehearse with your cast', choose='Choose a file', orpaste='or paste text', parse='Parse text',
   step2='Step 2 of 2', whichrole='Which role are you learning?', norole='View the full text without a role',
   full='Full text', seqall='Line by line', seqown='My lines', hint='Hint', first='First word',
   tapown='Tap a hidden line to reveal it', tapnext='Tap the text to reveal the next line',
   settings='Settings', size='Text size', lang='Language', night='Night mode', export='Export text with comments',
   myplays='My plays', myplaysn='My plays (2)', add='Add a play', invite='Invite your company — shared text and comments',
   guide='How to use', privacy='Privacy', terms='Terms of Service',
   cmthead='Comment on this spot', everyone='Everyone', onlyme='Only me', save='Save', cancel='Cancel',
   linkhead='Company link', copy='Copy', share='Share', done='Done',
   act='Act', scene='Scene', contents='Contents', lines='lines', role='role', play='play', company='company', comments='comments',
   linktext='Send the link to your company chat. It opens the play with all shared comments.',
   paste='JOHN:\nDid you come by today?\n\nMARY:\nYes, around six.',
   cast=[('JOHN', RED, 31), ('MARY', BLUE, 28), ('PETER', GREEN, 12)],
   scene_lines=[('JOHN', 'Did you come by today?'), ('MARY', 'Yes, around six. You weren\u2019t home.'),
                ('JOHN', 'Strange. I was here all evening.'), ('MARY', 'Then someone is lying.')],
   note='pause', plays=[('The Seagull', 'play, role Nina, company'), ('Hamlet', 'play, role Ophelia'), ('Short film', 'screenplay')]),
 'es': dict(eyebrow='Ensaya con tu elenco', choose='Elegir archivo', orpaste='o pega el texto', parse='Procesar texto',
   step2='Paso 2 de 2', whichrole='¿Qué papel vas a aprender?', norole='Ver el texto completo sin papel',
   full='Texto completo', seqall='Réplica a réplica', seqown='Mis réplicas', hint='Pista', first='Primera palabra',
   tapown='Toca una réplica oculta para mostrarla', tapnext='Toca el texto para mostrar la siguiente réplica',
   settings='Ajustes', size='Tamaño del texto', lang='Idioma', night='Modo noche', export='Exportar texto con comentarios',
   myplays='Mis obras', myplaysn='Mis obras (2)', add='Añadir obra', invite='Invitar a la compañía: texto y comentarios compartidos',
   guide='Cómo se usa', privacy='Privacidad', terms='Condiciones de uso',
   cmthead='Comentario sobre este punto', everyone='Todos', onlyme='Solo yo', save='Guardar', cancel='Cancelar',
   linkhead='Enlace para la compañía', copy='Copiar', share='Compartir', done='Listo',
   act='Acto', scene='Escena', contents='Índice', lines='réplicas', role='papel', play='obra', company='compañía', comments='comentarios',
   linktext='Envía el enlace al chat de la compañía. Abre la obra con todos los comentarios compartidos.',
   paste='JUAN:\n¿Has pasado hoy por aquí?\n\nMARÍA:\nSí, hacia las seis.',
   cast=[('JUAN', RED, 31), ('MARÍA', BLUE, 28), ('PEDRO', GREEN, 12)],
   scene_lines=[('JUAN', '¿Has pasado hoy por aquí?'), ('MARÍA', 'Sí, hacia las seis. No estabas.'),
                ('JUAN', 'Qué raro. Estuve aquí toda la tarde.'), ('MARÍA', 'Entonces alguien miente.')],
   note='pausa', plays=[('La gaviota', 'obra, papel Nina, compañía'), ('Hamlet', 'obra, papel Ofelia'), ('Cortometraje', 'guion')]),
 'ru': dict(eyebrow='Репетиция с труппой', choose='Выбрать файл', orpaste='или вставьте текст', parse='Разобрать текст',
   step2='Шаг 2 из 2', whichrole='Какую роль учим?', norole='Смотреть весь текст без роли',
   full='Весь текст', seqall='По репликам', seqown='Свои реплики', hint='Подсказка', first='Первое слово',
   tapown='Нажмите на скрытую реплику, чтобы открыть её', tapnext='Нажмите на текст, чтобы открыть следующую реплику',
   settings='Настройки', size='Размер текста', lang='Язык', night='Ночной режим', export='Выгрузить текст с комментариями',
   myplays='Мои пьесы', myplaysn='Мои пьесы (2)', add='Добавить пьесу', invite='Пригласить труппу — общий текст и комментарии',
   guide='Как пользоваться', privacy='Конфиденциальность', terms='Условия использования',
   cmthead='Комментарий к этому месту', everyone='Видят все', onlyme='Только мне', save='Сохранить', cancel='Отмена',
   linkhead='Ссылка для труппы', copy='Скопировать', share='Поделиться', done='Готово',
   act='Акт', scene='Сцена', contents='Оглавление', lines='реплик', role='роль', play='пьеса', company='труппа', comments='комментариев',
   linktext='Отправьте ссылку в чат труппы. По ней откроется пьеса со всеми общими комментариями.',
   paste='ИВАН:\nТы сегодня приходила?\n\nМАРИЯ:\nДа, около шести.',
   cast=[('ИВАН', RED, 31), ('МАРИЯ', BLUE, 28), ('ПЁТР', GREEN, 12)],
   scene_lines=[('ИВАН', 'Ты сегодня приходила?'), ('МАРИЯ', 'Да, около шести. Тебя не было дома.'),
                ('ИВАН', 'Странно. Я весь вечер был здесь.'), ('МАРИЯ', 'Значит, кто-то врёт.')],
   note='пауза', plays=[('Чайка', 'пьеса, роль Нина, труппа'), ('Гамлет', 'пьеса, роль Офелия'), ('Короткий метр', 'сценарий')]),
}

# ---------- Маски реплик (как в приложении) ----------
def hint_mask(text, seed):
    rnd = random.Random(seed)
    out = []
    for word in text.split(' '):
        shown, last, w = 0, -10, ''
        for i, ch in enumerate(word):
            if ch.isalpha():
                vis = shown < 3 and i - last >= 2 and rnd.random() < 0.5
                if vis:
                    shown += 1; last = i
                    w += '<span class="fw">' + esc(ch) + '</span>'
                else:
                    w += '<span class="dots">' + esc(ch) + '</span>'
            else:
                w += esc(ch)
        out.append(w)
    return ' '.join(out)

def first_mask(text):
    first, _, rest = text.partition(' ')
    return '<span class="fw">' + esc(first) + '</span> <span class="dots">' + esc(''.join('_' if not c.isspace() else c for c in rest)) + '</span>'

def line(who, color, text_html, own=False, extra=''):
    return ('<div class="m-line' + (' own' if own else '') + extra + '" style="border-left-color:' + color + '">'
            '<div class="who" style="color:' + color + '">' + esc(who) + '</div><div class="txt">' + text_html + '</div></div>')

def masked(who, color, inner, tappable=False):
    return ('<div class="m-line' + (' tappable' if tappable else '') + '" style="border-left-color:' + color + '">'
            '<div class="who" style="color:' + color + '">' + esc(who) + '</div><div class="txt"><div class="mask">' + inner + '</div></div></div>')

def colors(u):
    return {n: c for n, c, _ in u['cast']}

def pin(n, cls=''):
    return '<span class="pin ' + cls + '" aria-hidden="true">' + str(n) + '</span>'

def phone(inner, cls=''):
    return '<div class="phone ' + cls + '" aria-hidden="true"><div class="screen">' + inner + '</div></div>'

def topbar(u, mode_label, role=True, sync=True, pins=False):
    me = u['cast'][1]
    return ('<div class="m-top">'
            '<span class="ib">&#9776;' + (pin(1) if pins else '') + '</span>'
            + ('<span class="m-role" style="background:' + me[1] + '">' + esc(me[0]) + (pin(2) if pins else '') + '</span>' if role else '')
            + '<span class="m-mode"><span class="ml">&#9660; ' + esc(mode_label) + '</span>' + (pin(3) if pins else '') + '</span>'
            + ('<span class="ib sync">&#9729;&#xFE0E;' + (pin(4) if pins else '') + '</span>' if sync else '')
            + '<span class="ib gear">&#9881;' + (pin(5) if pins else '') + '</span>'
            '</div>')

# ---------- Макеты ----------
def fig_upload(u):
    return phone('<div class="m-upload">'
        '<div class="eyebrow">' + esc(u['eyebrow']) + '</div>'
        '<div class="brand">Elenco</div>'
        '<div class="dz"><div class="ic">&#9636;</div><div class="lb">' + esc(u['choose']) + '</div><div class="hn">txt, fountain, fdx, pdf, docx</div>' + pin(1) + '</div>'
        '<div class="or">' + esc(u['orpaste']) + '</div>'
        '<div class="ta">' + esc(u['paste']).replace('\n', '<br>') + pin(2) + '</div>'
        '<div class="m-btn">' + esc(u['parse']) + '</div>'
        '</div>')

def fig_role(u):
    tapes = ''
    rots = ['-2deg', '1.5deg', '-1deg']
    for i, (n, c, k) in enumerate(u['cast']):
        tapes += ('<span class="tape' + (' sel' if i == 1 else '') + '" style="background:' + c + ';--rot:' + rots[i] + '">' + esc(n)
                  + '<span class="cnt">' + str(k) + ' ' + esc(u['lines']) + '</span></span>')
    return phone('<div class="m-roles">'
        '<div class="eyebrow">' + esc(u['step2']) + '</div>'
        '<div class="h">' + esc(u['whichrole']) + '</div>'
        '<div class="tapes">' + tapes + '</div>'
        '<div class="m-btn ghost">' + esc(u['norole']) + '</div>'
        '</div>', 'short')

def page_full(u, mode, me_idx=1, reveal_one=False):
    """Страница текста в выбранном режиме."""
    col = colors(u)
    me = u['cast'][me_idx][0]
    L = u['scene_lines']
    out = ''
    if mode == 'full':
        for w, t in L:
            out += line(w, col[w], esc(t))
    elif mode == 'seqown':
        own_seen = 0
        for w, t in L:
            if w == me:
                own_seen += 1
                if reveal_one and own_seen == 1:
                    out += line(w, col[w], esc(t), own=True)
                else:
                    out += masked(w, col[w], '&middot;&middot;&middot;', tappable=True)
            else:
                out += line(w, col[w], esc(t))
    else:
        # по репликам / подсказка / первое слово: текст до следующей своей реплики
        for w, t in L:
            if w == me:
                if mode == 'seqall':
                    inner = '&middot;&middot;&middot;'
                elif mode == 'hint':
                    inner = hint_mask(t, 7)
                else:
                    inner = first_mask(t)
                out += masked(w, col[w], inner)
                break
            out += line(w, col[w], esc(t))
    return '<div class="m-page">' + out + '</div>'

def fig_read(u):
    return phone(topbar(u, u['seqown'], pins=True)
        + '<div class="m-prog"><i style="width:40%"></i>' + pin(6) + '</div>'
        + '<div class="m-stage">' + page_full(u, 'seqown', reveal_one=True) + '</div>'
        + '<div class="m-hint">' + esc(u['tapown']) + '</div>', 'tall')

def fig_mode(u, mode):
    label = {'full': u['full'], 'seqall': u['seqall'], 'seqown': u['seqown'], 'hint': u['hint'], 'first': u['first']}[mode]
    return ('<div class="mini" aria-hidden="true">' + topbar(u, label, sync=False)
            + '<div class="m-stage">' + page_full(u, mode) + '</div></div>')

def fig_toc(u):
    rows = [(u['full'], 0, False), (u['act'] + ' 1', 0, False), (u['scene'] + ' 1', 1, False), (u['scene'] + ' 2', 1, True),
            (u['scene'] + ' 3', 1, False), (u['act'] + ' 2', 0, False), (u['scene'] + ' 1', 1, False)]
    r = ''.join('<div class="toc-row' + (' sub' if s else '') + (' active' if a else '') + '">' + esc(n) + '</div>' for n, s, a in rows)
    return phone('<div class="m-head"><span class="eyebrow">' + esc(u['contents']) + '</span></div><div class="m-toc">' + r + '</div>')

def fig_comment(u):
    col = colors(u)
    (w1, t1), (w2, t2) = u['scene_lines'][0], u['scene_lines'][1]
    first, _, rest = t2.partition(' ')
    t2html = esc(first) + ' <span class="cmt">&#9998;&nbsp;' + esc(u['note']) + '</span> ' + esc(rest)
    page = '<div class="m-page">' + line(w1, col[w1], esc(t1)) + line(w2, col[w2], t2html, own=True) + '</div>'
    sheet = ('<div class="m-sheet">'
             '<div class="st">' + esc(u['cmthead']) + '</div>'
             '<div class="ctx"><b>' + esc(w2) + '</b> ' + esc(first) + ' <span class="caret">|</span>' + esc(rest[:18]) + '…</div>'
             '<div class="inp">' + esc(u['note']) + '<span class="cur"></span></div>'
             '<div class="seg"><span class="on">' + esc(u['everyone']) + '</span><span>' + esc(u['onlyme']) + '</span>' + pin(2) + '</div>'
             '<div class="acts"><span class="m-btn ghost sm">' + esc(u['cancel']) + '</span><span class="m-btn sm">' + esc(u['save']) + '</span></div>'
             '</div>')
    return phone(topbar(u, u['full'], sync=True) + '<div class="m-stage">' + page + '</div>'
                 + '<div class="m-press">' + pin(1) + '</div>' + '<div class="m-backdrop">' + sheet + '</div>', 'tall')

def fig_library(u):
    rows = ''
    for i, (t, s) in enumerate(u['plays']):
        rows += ('<div class="lib-row' + (' current' if i == 0 else '') + '"><div><div class="lt">' + esc(t) + '</div><div class="ls">' + esc(s) + '</div></div>'
                 '<span class="more">&#8943;' + (pin(1) if i == 0 else '') + '</span></div>')
    return phone('<div class="m-head"><span class="ib">&#8592;</span><span class="eyebrow">' + esc(u['myplays']) + '</span></div>'
                 '<div class="m-lib">' + rows + '</div><div class="m-libadd"><span class="m-btn">' + esc(u['add']) + '</span></div>')

def fig_invite(u):
    def qbit(x, y):
        for fx, fy in ((0, 0), (14, 0), (0, 14)):
            if fx <= x < fx + 7 and fy <= y < fy + 7:
                dx, dy = x - fx, y - fy
                return dx in (0, 6) or dy in (0, 6) or (2 <= dx <= 4 and 2 <= dy <= 4)
            if fx - 1 <= x <= fx + 7 and fy - 1 <= y <= fy + 7:
                return False
        return (x * 31 + y * 17 + x * y * 7) % 11 < 5
    qr = ''.join('<i class="q' + ('1' if qbit(x, y) else '0') + '"></i>' for y in range(21) for x in range(21))
    sheet = ('<div class="m-sheet">'
             '<div class="st">' + esc(u['linkhead']) + '</div>'
             '<div class="txt">' + esc(u['linktext']) + '</div>'
             '<div class="fld">alkosu.github.io/Elenco/app/#t=1aB…</div>'
             '<div class="qr">' + qr + '</div>'
             '<div class="acts"><span class="m-btn ghost sm">' + esc(u['done']) + '</span><span class="m-btn ghost sm">' + esc(u['copy']) + '</span><span class="m-btn sm">' + esc(u['share']) + '</span></div>'
             '</div>')
    return phone(topbar(u, u['seqall']) + '<div class="m-stage">' + page_full(u, 'full') + '</div><div class="m-backdrop">' + sheet + '</div>', 'tall')

def fig_settings(u):
    return phone(topbar(u, u['seqall']) + '<div class="m-set">'
        '<div class="row"><span class="sl">' + esc(u['size']) + '</span><span class="stepper"><b>&minus;</b><em>1.0&times;</em><b>+</b></span></div>'
        '<div class="row"><span class="sl">' + esc(u['lang']) + '</span><span class="lseg"><i>RU</i><i class="on">EN</i><i>ES</i></span></div>'
        '<div class="row"><span class="sl">' + esc(u['night']) + '</span><span class="sw"><i></i></span></div>'
        '<div class="lnk">' + esc(u['export']) + '</div>'
        '<div class="lnk">' + esc(u['myplaysn']) + '</div>'
        '<div class="lnk">' + esc(u['add']) + '</div>'
        '<div class="lnk">' + esc(u['invite']) + '</div>'
        '<div class="legal"><span class="g">' + esc(u['guide']) + '</span> · ' + esc(u['privacy']) + ' · ' + esc(u['terms']) + '</div>'
        '</div>', 'tall')

def sync_states(u, labels):
    items = [('<span class="ib sync">&#9729;&#xFE0E;</span>', labels[0]),
             ('<span class="ib sync busy">&#8635;</span>', labels[1]),
             ('<span class="ib sync warn">&#9729;&#xFE0E;<span class="badge">2</span></span>', labels[2]),
             ('<span class="ib sync warn">&#9729;&#xFE0E;<span class="badge">!</span></span>', labels[3])]
    return '<ul class="states">' + ''.join('<li>' + a + '<span>' + esc(b) + '</span></li>' for a, b in items) + '</ul>'

# ---------- Тексты инструкции ----------
T = {}
T['en'] = dict(
 htmltitle='How to use Elenco', title='How to use Elenco',
 lead='Elenco helps you learn your role: it hides your lines so you say them from memory and shows everyone else\u2019s. Everything below takes about five minutes to read.',
 open='Open Elenco', back='About Elenco', toc='On this page',
 s=[
  ('load', 'Load the script', '''<p>Open the app and <b>choose a file</b> <span class="pin">1</span> or <b>paste the text</b> <span class="pin">2</span> and tap “Parse text”. The script stays in your browser; nothing is uploaded.</p>
<p>Elenco understands plays written in any of these ways, each line in its own paragraph:</p>
<pre>JOHN: Did you come by today?
John (quietly) — Did you come by today?
JOHN. Did you come by today?</pre>
<p>In the third format, text in <i>italics</i> (in a Word file) is read as stage directions. Screenplays in standard format are also supported: Fountain, Final Draft (.fdx), PDF, Word (.docx) and .txt.</p>
<p class="note">A scanned PDF is a picture with no text in it. Export the PDF from the program you wrote it in, or save the file as .docx.</p>''', 'upload'),
  ('role', 'Pick your role', '''<p>Elenco finds all the characters and shows them as coloured tapes with the number of lines each one has. Tap your role.</p>
<p>If you only want to read the play, choose “View the full text without a role”. You can change role at any time by tapping the role tag at the top of the screen.</p>''', 'role'),
  ('screen', 'The rehearsal screen', '''<ol class="legend">
<li><b>Contents</b>: rehearse the whole play or just one act or scene.</li>
<li><b>Your role</b>: tap to pick another one.</li>
<li><b>Mode</b>: how your lines are hidden (see the next section).</li>
<li><b>Company sync</b>: only appears when you rehearse with your company.</li>
<li><b>Settings</b>: text size, language, night mode, your plays and comments.</li>
<li><b>Progress</b>: how many of your lines you have already opened.</li>
</ol>
<p>Your own lines have a light amber background so you can find them at a glance.</p>''', 'read'),
  ('modes', 'Five ways to rehearse', None, 'modes'),
  ('contents', 'Rehearse one scene at a time', '''<p>Tap <b>&#9776;</b> to open the contents. Pick an act or a scene and Elenco shows only that part; the progress bar counts your lines in it. “Full text” brings the whole play back.</p>
<p>Acts and scenes are found automatically from headings such as “ACT 1” or “SCENE 2”, and from INT./EXT. scene headings in screenplays.</p>''', 'toc'),
  ('comments', 'Notes in the script', '''<p><b>Long-press a word</b> <span class="pin">1</span> and write a note about delivery, a pause or blocking. It appears in the text right where you pressed, in blue italics. Tap a note to edit or delete it. The <b>&#9998;</b> button at the top hides all notes and shows them again.</p>
<p>When you rehearse with your company, choose who sees the note <span class="pin">2</span>: <b>Everyone</b> shares it with the whole company, <b>Only me</b> keeps it on your device (marked with a lock).</p>
<p>Settings → <b>Export text with comments</b> downloads the script with your notes as a text file. In it, each note is written as <code>*/ note /*</code>.</p>''', 'comment'),
  ('plays', 'Several plays', '''<p>Settings → <b>My plays</b> lists every play on this device. Each one keeps its own role, progress and notes, so you can switch between productions.</p>
<p>The <b>&#8943;</b> button <span class="pin">1</span> lets you rename a play, export it with comments or delete it. Before deleting, Elenco offers to export your notes. “Add a play” loads a new script without losing the others.</p>''', 'library'),
  ('company', 'Rehearse with your company', None, 'company'),
  ('settings', 'Settings', '''<p>Tap <b>&#9881;</b> to open settings:</p>
<ul>
<li><b>Text size</b>: make the script bigger or smaller.</li>
<li><b>Language</b>: English, Spanish or Russian.</li>
<li><b>Night mode</b>: a dark page for rehearsing in a dim hall.</li>
<li>Export with comments, your plays, adding a play and inviting your company.</li>
<li>A link to this guide, the Privacy Policy and the Terms of Service.</li>
</ul>''', 'settings'),
  ('tips', 'Good to know', '''<ul>
<li><b>Your plays live in this browser.</b> Clearing the browser\u2019s data or using private mode removes them. Export your notes from time to time, or rehearse with a company: shared notes are kept in the company spreadsheet.</li>
<li><b>On another phone or computer</b>, open the company link or load the script again.</li>
<li><b>On a phone</b>, add Elenco to your home screen (Share → Add to Home Screen in Safari, ⋮ → Add to Home screen in Chrome) and it opens like an app.</li>
<li><b>Elenco is free</b>, needs no account and has no ads.</li>
<li>Questions or ideas: <a href="mailto:alkosu.es@gmail.com">alkosu.es@gmail.com</a>.</li>
</ul>''', None),
 ],
 modes=[
  ('full', 'Full text', 'Everything is visible. Use it to read the play and learn the context.'),
  ('seqall', 'Line by line', 'The text appears up to your next line, which is hidden. Say it, then tap anywhere: your line opens and the text runs on to the next one.'),
  ('seqown', 'My lines', 'The whole scene is visible and all your lines are hidden. Tap a hidden line to open only that one. Good for checking yourself in any order.'),
  ('hint', 'Hint', 'Like “Line by line”, but a few letters of each word show through. Use it while the text is still new.'),
  ('first', 'First word', 'Only the first word of your line is shown. The last step before rehearsing without help.'),
 ],
 modes_intro='<p>Switch modes with the menu at the top <span class="pin">3</span>. Choosing the same mode again starts it over.</p>',
 company_steps=[
  ('Director', '<ol><li>Load the script and open Settings → <b>Invite your company</b>.</li><li>Sign in with Google. Elenco creates a spreadsheet with the script in <b>your</b> Google Drive.</li><li>Send the link or show the QR code to the company.</li></ol>'),
  ('Actors', '<ol><li>Open the link: the play opens with all the shared notes. Reading needs no account.</li><li>To write notes for everyone, tap <b>&#9729;</b> and sign in with Google once.</li><li>Google asks you to select the company spreadsheet: click it, then “Select”.</li></ol>'),
  ('Everyone', '<ol><li>Shared notes arrive by themselves, about every 45 seconds.</li><li>Notes written offline wait and are sent later.</li><li>Private notes are never sent anywhere.</li></ol>'),
 ],
 company_intro='<p>One person, usually the director, creates a shared copy of the script; the rest join with a link. There is no server and nothing to install: the shared text and notes are stored in a Google spreadsheet on the director\u2019s Drive.</p>',
 sync_title='The &#9729; button',
 sync=['Notes are up to date', 'Updating', 'Notes waiting to be sent', 'Sign in or check the connection — tap it'],
 company_notes='<ul><li>The owner can open the spreadsheet from Settings → “Open company spreadsheet”. Don\u2019t rename its sheets or reorder its columns.</li><li>“Leave the company” keeps the script and your private notes on your device; you can come back with the same link.</li><li>Elenco only gets access to the files it creates or that you select. It can\u2019t see the rest of your Drive. <a href="privacy.html#en">Privacy Policy</a></li></ul>',
 footer='Elenco · free web app for actors',
)
T['es'] = dict(
 htmltitle='Cómo usar Elenco', title='Cómo usar Elenco',
 lead='Elenco te ayuda a aprender tu papel: oculta tus réplicas para que las digas de memoria y te muestra las del resto. Leer esta guía lleva unos cinco minutos.',
 open='Abrir Elenco', back='Sobre Elenco', toc='En esta página',
 s=[
  ('load', 'Carga el texto', '''<p>Abre la aplicación y <b>elige un archivo</b> <span class="pin">1</span> o <b>pega el texto</b> <span class="pin">2</span> y toca «Procesar texto». El texto se queda en tu navegador: no se sube a ningún sitio.</p>
<p>Elenco entiende obras escritas de cualquiera de estas formas, cada réplica en su propio párrafo:</p>
<pre>JUAN: ¿Has pasado hoy por aquí?
Juan (en voz baja) — ¿Has pasado hoy por aquí?
JUAN. ¿Has pasado hoy por aquí?</pre>
<p>En el tercer formato, el texto en <i>cursiva</i> (en un archivo de Word) se lee como acotación. También admite guiones en formato estándar: Fountain, Final Draft (.fdx), PDF, Word (.docx) y .txt.</p>
<p class="note">Un PDF escaneado es una imagen sin texto. Exporta el PDF desde el programa en el que lo escribiste o guarda el archivo como .docx.</p>''', 'upload'),
  ('role', 'Elige tu papel', '''<p>Elenco encuentra todos los personajes y los muestra como cintas de colores con el número de réplicas de cada uno. Toca tu papel.</p>
<p>Si solo quieres leer la obra, elige «Ver el texto completo sin papel». Puedes cambiar de papel cuando quieras tocando la etiqueta del papel arriba.</p>''', 'role'),
  ('screen', 'La pantalla de ensayo', '''<ol class="legend">
<li><b>Índice</b>: ensaya toda la obra o solo un acto o una escena.</li>
<li><b>Tu papel</b>: tócalo para elegir otro.</li>
<li><b>Modo</b>: cómo se ocultan tus réplicas (ver la siguiente sección).</li>
<li><b>Sincronización</b>: solo aparece cuando ensayas con tu compañía.</li>
<li><b>Ajustes</b>: tamaño del texto, idioma, modo noche, tus obras y comentarios.</li>
<li><b>Progreso</b>: cuántas de tus réplicas has abierto ya.</li>
</ol>
<p>Tus réplicas tienen un fondo ámbar claro para encontrarlas de un vistazo.</p>''', 'read'),
  ('modes', 'Cinco formas de ensayar', None, 'modes'),
  ('contents', 'Ensaya escena a escena', '''<p>Toca <b>&#9776;</b> para abrir el índice. Elige un acto o una escena y Elenco muestra solo esa parte; la barra de progreso cuenta tus réplicas en ella. «Texto completo» vuelve a mostrar toda la obra.</p>
<p>Los actos y escenas se detectan solos a partir de títulos como «ACTO 1» o «ESCENA 2», y de los encabezados INT./EXT. de los guiones.</p>''', 'toc'),
  ('comments', 'Notas en el texto', '''<p><b>Mantén pulsada una palabra</b> <span class="pin">1</span> y escribe una nota sobre la entonación, una pausa o el movimiento. Aparece en el texto justo donde pulsaste, en cursiva azul. Toca una nota para editarla o borrarla. El botón <b>&#9998;</b> de arriba oculta todas las notas y las vuelve a mostrar.</p>
<p>Cuando ensayas con tu compañía, elige quién ve la nota <span class="pin">2</span>: <b>Todos</b> la comparte con toda la compañía, <b>Solo yo</b> la guarda en tu dispositivo (marcada con un candado).</p>
<p>Ajustes → <b>Exportar texto con comentarios</b> descarga el texto con tus notas como archivo de texto. En él, cada nota aparece como <code>*/ nota /*</code>.</p>''', 'comment'),
  ('plays', 'Varias obras', '''<p>Ajustes → <b>Mis obras</b> muestra todas las obras de este dispositivo. Cada una guarda su papel, su progreso y sus notas, así que puedes pasar de un montaje a otro.</p>
<p>El botón <b>&#8943;</b> <span class="pin">1</span> permite renombrar una obra, exportarla con comentarios o eliminarla. Antes de eliminarla, Elenco te ofrece exportar tus notas. «Añadir obra» carga un texto nuevo sin perder los demás.</p>''', 'library'),
  ('company', 'Ensaya con tu compañía', None, 'company'),
  ('settings', 'Ajustes', '''<p>Toca <b>&#9881;</b> para abrir los ajustes:</p>
<ul>
<li><b>Tamaño del texto</b>: agranda o reduce el texto.</li>
<li><b>Idioma</b>: inglés, español o ruso.</li>
<li><b>Modo noche</b>: página oscura para ensayar en una sala con poca luz.</li>
<li>Exportar con comentarios, tus obras, añadir una obra e invitar a la compañía.</li>
<li>Un enlace a esta guía, a la Política de privacidad y a las Condiciones de uso.</li>
</ul>''', 'settings'),
  ('tips', 'Conviene saber', '''<ul>
<li><b>Tus obras se guardan en este navegador.</b> Si borras los datos del navegador o usas el modo privado, desaparecen. Exporta tus notas de vez en cuando o ensaya con una compañía: las notas compartidas se guardan en la hoja de la compañía.</li>
<li><b>En otro móvil u ordenador</b>, abre el enlace de la compañía o vuelve a cargar el texto.</li>
<li><b>En el móvil</b>, añade Elenco a la pantalla de inicio (Compartir → Añadir a pantalla de inicio en Safari, ⋮ → Añadir a pantalla de inicio en Chrome) y se abrirá como una app.</li>
<li><b>Elenco es gratis</b>, no necesita cuenta y no tiene anuncios.</li>
<li>Dudas o ideas: <a href="mailto:alkosu.es@gmail.com">alkosu.es@gmail.com</a>.</li>
</ul>''', None),
 ],
 modes=[
  ('full', 'Texto completo', 'Todo está a la vista. Para leer la obra y entender el contexto.'),
  ('seqall', 'Réplica a réplica', 'El texto aparece hasta tu siguiente réplica, que está oculta. Dila y toca en cualquier sitio: tu réplica se abre y el texto avanza hasta la siguiente.'),
  ('seqown', 'Mis réplicas', 'Toda la escena está a la vista y tus réplicas, ocultas. Toca una réplica oculta para abrir solo esa. Sirve para comprobarte en cualquier orden.'),
  ('hint', 'Pista', 'Como «Réplica a réplica», pero se ven algunas letras de cada palabra. Útil mientras el texto aún es nuevo.'),
  ('first', 'Primera palabra', 'Solo se ve la primera palabra de tu réplica. El último paso antes de ensayar sin ayuda.'),
 ],
 modes_intro='<p>Cambia de modo con el menú de arriba <span class="pin">3</span>. Si eliges otra vez el mismo modo, empieza de nuevo.</p>',
 company_steps=[
  ('Dirección', '<ol><li>Carga el texto y abre Ajustes → <b>Invitar a la compañía</b>.</li><li>Inicia sesión con Google. Elenco crea una hoja de cálculo con el texto en <b>tu</b> Google Drive.</li><li>Envía el enlace o enseña el código QR a la compañía.</li></ol>'),
  ('Actores', '<ol><li>Abre el enlace: la obra se abre con todas las notas compartidas. Para leer no hace falta cuenta.</li><li>Para escribir notas para todos, toca <b>&#9729;</b> e inicia sesión con Google una vez.</li><li>Google te pide seleccionar la hoja de la compañía: haz clic en ella y luego en «Seleccionar».</li></ol>'),
  ('Todos', '<ol><li>Las notas compartidas llegan solas, cada 45 segundos más o menos.</li><li>Las notas escritas sin conexión esperan y se envían después.</li><li>Las notas privadas no se envían nunca.</li></ol>'),
 ],
 company_intro='<p>Una persona, normalmente quien dirige, crea una copia compartida del texto; el resto se une con un enlace. No hay servidor ni nada que instalar: el texto y las notas compartidas se guardan en una hoja de cálculo de Google en el Drive de quien dirige.</p>',
 sync_title='El botón &#9729;',
 sync=['Notas al día', 'Actualizando', 'Notas pendientes de enviar', 'Inicia sesión o revisa la conexión: tócalo'],
 company_notes='<ul><li>Quien creó la hoja puede abrirla desde Ajustes → «Abrir la hoja de la compañía». No cambies el nombre de las pestañas ni el orden de las columnas.</li><li>«Salir de la compañía» deja el texto y tus notas privadas en tu dispositivo; puedes volver con el mismo enlace.</li><li>Elenco solo accede a los archivos que crea o que tú seleccionas. No ve el resto de tu Drive. <a href="privacy.html#es">Política de privacidad</a></li></ul>',
 footer='Elenco · aplicación web gratuita para actores',
)
T['ru'] = dict(
 htmltitle='Как пользоваться Elenco', title='Как пользоваться Elenco',
 lead='Elenco помогает выучить роль: прячет ваши реплики, чтобы вы произносили их по памяти, и показывает реплики остальных. Вся инструкция читается минут за пять.',
 open='Открыть Elenco', back='О приложении', toc='На этой странице',
 s=[
  ('load', 'Загрузите текст', '''<p>Откройте приложение и <b>выберите файл</b> <span class="pin">1</span> или <b>вставьте текст</b> <span class="pin">2</span> и нажмите «Разобрать текст». Текст остаётся в вашем браузере и никуда не отправляется.</p>
<p>Elenco понимает пьесы, записанные любым из этих способов, каждая реплика отдельным абзацем:</p>
<pre>ИВАН: Ты сегодня приходила?
Иван (тихо) — Ты сегодня приходила?
ИВАН. Ты сегодня приходила?</pre>
<p>В третьем формате текст, набранный <i>курсивом</i> (в файле Word), считается ремаркой. Поддерживаются и сценарии в формате американки: Fountain, Final Draft (.fdx), PDF, Word (.docx) и .txt.</p>
<p class="note">Отсканированный PDF — это картинка, текста в нём нет. Сохраните PDF из программы, в которой текст набран, или сохраните файл как .docx.</p>''', 'upload'),
  ('role', 'Выберите роль', '''<p>Elenco находит всех персонажей и показывает их цветными ленточками с числом реплик у каждого. Нажмите на свою роль.</p>
<p>Если нужно просто прочитать пьесу, выберите «Смотреть весь текст без роли». Сменить роль можно в любой момент: нажмите на ярлык роли вверху экрана.</p>''', 'role'),
  ('screen', 'Экран репетиции', '''<ol class="legend">
<li><b>Оглавление</b>: вся пьеса, отдельный акт или сцена.</li>
<li><b>Ваша роль</b>: нажмите, чтобы выбрать другую.</li>
<li><b>Режим</b>: как прячутся ваши реплики (см. следующий раздел).</li>
<li><b>Синхронизация с труппой</b>: появляется, только когда вы репетируете с труппой.</li>
<li><b>Настройки</b>: размер текста, язык, ночной режим, пьесы и комментарии.</li>
<li><b>Прогресс</b>: сколько ваших реплик уже открыто.</li>
</ol>
<p>Ваши реплики подсвечены светло-янтарным фоном, их легко найти глазами.</p>''', 'read'),
  ('modes', 'Пять режимов репетиции', None, 'modes'),
  ('contents', 'Репетируйте по сценам', '''<p>Нажмите <b>&#9776;</b>, чтобы открыть оглавление. Выберите акт или сцену, и Elenco покажет только эту часть; прогресс считается по вашим репликам в ней. «Весь текст» возвращает пьесу целиком.</p>
<p>Акты и сцены находятся сами по заголовкам вроде «АКТ 1» или «СЦЕНА 2», а в сценариях по заголовкам сцен ИНТ./НАТ. и INT./EXT.</p>''', 'toc'),
  ('comments', 'Заметки в тексте', '''<p><b>Долгое нажатие на слово</b> <span class="pin">1</span> открывает поле для заметки: интонация, пауза, мизансцена. Заметка появляется в тексте ровно там, где вы нажали, синим курсивом. Нажатие на заметку — изменить или удалить её. Кнопка <b>&#9998;</b> вверху прячет все заметки и показывает их снова.</p>
<p>Когда вы репетируете с труппой, выберите, кто видит заметку <span class="pin">2</span>: <b>Видят все</b> — вся труппа, <b>Только мне</b> — хранится только на вашем устройстве (с замочком).</p>
<p>Настройки → <b>Выгрузить текст с комментариями</b> скачивает текст с вашими заметками в текстовом файле. В нём каждая заметка записана как <code>*/ заметка /*</code>.</p>''', 'comment'),
  ('plays', 'Несколько пьес', '''<p>Настройки → <b>Мои пьесы</b> — список всех пьес на этом устройстве. У каждой своя роль, прогресс и заметки, так что можно переключаться между постановками.</p>
<p>Кнопка <b>&#8943;</b> <span class="pin">1</span>: переименовать пьесу, выгрузить с комментариями или удалить. Перед удалением Elenco предложит выгрузить заметки. «Добавить пьесу» загружает новый текст, не трогая остальные.</p>''', 'library'),
  ('company', 'Репетиция с труппой', None, 'company'),
  ('settings', 'Настройки', '''<p>Нажмите <b>&#9881;</b>, чтобы открыть настройки:</p>
<ul>
<li><b>Размер текста</b>: крупнее или мельче.</li>
<li><b>Язык</b>: английский, испанский или русский.</li>
<li><b>Ночной режим</b>: тёмная страница для репетиции в полутёмном зале.</li>
<li>Выгрузка с комментариями, мои пьесы, добавление пьесы и приглашение труппы.</li>
<li>Ссылка на эту инструкцию, политику конфиденциальности и условия использования.</li>
</ul>''', 'settings'),
  ('tips', 'Полезно знать', '''<ul>
<li><b>Пьесы хранятся в этом браузере.</b> Если очистить данные браузера или открыть приложение в приватном режиме, они пропадут. Время от времени выгружайте заметки или репетируйте с труппой: общие заметки хранятся в таблице труппы.</li>
<li><b>На другом телефоне или компьютере</b> откройте ссылку труппы или загрузите текст заново.</li>
<li><b>На телефоне</b> добавьте Elenco на главный экран (Поделиться → На экран «Домой» в Safari, ⋮ → Добавить на главный экран в Chrome), и он будет открываться как приложение.</li>
<li><b>Elenco бесплатен</b>, не требует регистрации и не показывает рекламу.</li>
<li>Вопросы и идеи: <a href="mailto:alkosu.es@gmail.com">alkosu.es@gmail.com</a>.</li>
</ul>''', None),
 ],
 modes=[
  ('full', 'Весь текст', 'Всё видно. Чтобы прочитать пьесу и понять контекст.'),
  ('seqall', 'По репликам', 'Текст открывается до вашей следующей реплики, она скрыта. Произнесите её и нажмите в любом месте: реплика откроется, а текст пойдёт дальше до следующей.'),
  ('seqown', 'Свои реплики', 'Вся сцена видна, все ваши реплики скрыты. Нажатие на скрытую реплику открывает только её. Удобно проверять себя в любом порядке.'),
  ('hint', 'Подсказка', 'Как «По репликам», но в каждом слове видно несколько букв. Пока текст ещё новый.'),
  ('first', 'Первое слово', 'Видно только первое слово вашей реплики. Последний шаг перед репетицией без подсказок.'),
 ],
 modes_intro='<p>Режим переключается в меню вверху <span class="pin">3</span>. Если выбрать тот же режим ещё раз, он начнётся сначала.</p>',
 company_steps=[
  ('Режиссёр', '<ol><li>Загрузите текст и откройте Настройки → <b>Пригласить труппу</b>.</li><li>Войдите через Google. Elenco создаст таблицу с текстом пьесы на <b>вашем</b> Google Диске.</li><li>Отправьте ссылку в чат труппы или покажите QR-код.</li></ol>'),
  ('Актёры', '<ol><li>Откройте ссылку: пьеса откроется со всеми общими заметками. Чтобы читать, аккаунт не нужен.</li><li>Чтобы писать заметки для всех, нажмите <b>&#9729;</b> и один раз войдите через Google.</li><li>Google попросит выбрать таблицу труппы: нажмите на неё, затем «Выбрать».</li></ol>'),
  ('Все', '<ol><li>Общие заметки приходят сами, примерно раз в 45 секунд.</li><li>Заметки, написанные без интернета, ждут и отправляются позже.</li><li>Личные заметки никуда не отправляются.</li></ol>'),
 ],
 company_intro='<p>Один человек, обычно режиссёр, создаёт общую копию текста, остальные подключаются по ссылке. Сервера нет и ничего не нужно устанавливать: общий текст и заметки хранятся в Google-таблице на Диске режиссёра.</p>',
 sync_title='Кнопка &#9729;',
 sync=['Заметки обновлены', 'Обновляется', 'Есть неотправленные заметки', 'Нужно войти или нет связи — нажмите'],
 company_notes='<ul><li>Создатель труппы может открыть таблицу: Настройки → «Открыть таблицу труппы». Не переименовывайте листы и не меняйте порядок колонок.</li><li>«Выйти из труппы» оставляет текст и личные заметки на устройстве; вернуться можно по той же ссылке.</li><li>Elenco получает доступ только к файлам, которые создал сам или которые выбрали вы. Остальной Диск ему не виден. <a href="privacy.html#ru">Политика конфиденциальности</a></li></ul>',
 footer='Elenco · бесплатное веб-приложение для актёров',
)

for _k in UI: UI[_k]['code'] = _k

FIG = {'upload': fig_upload, 'role': fig_role, 'read': fig_read, 'toc': fig_toc, 'comment': fig_comment,
       'library': fig_library, 'settings': fig_settings}

def section_html(lang, num, sid, h, body, fig):
    u, t = UI[lang], T[lang]
    aid = lang + '-' + sid
    head = '<h2><span class="num">' + str(num) + '</span>' + h + '</h2>'
    if sid == 'modes':
        cards = ''
        for mid, name, desc in t['modes']:
            cards += ('<figure class="mode-card">' + fig_mode(u, mid) + '<figcaption><b>' + esc(name) + '</b>' + esc(desc) + '</figcaption></figure>')
        return '<section class="step wide" id="' + aid + '">' + head + t['modes_intro'] + '<div class="modes">' + cards + '</div></section>'
    if sid == 'company':
        cols = ''.join('<div class="flow-col"><div class="flow-h">' + esc(a) + '</div>' + b + '</div>' for a, b in t['company_steps'])
        return ('<section class="step wide" id="' + aid + '">' + head + t['company_intro']
                + '<div class="company"><div class="flow">' + cols + '</div>'
                + '<div class="company-fig">' + fig_invite(u) + '</div></div>'
                + '<div class="sync-box"><h3>' + t['sync_title'] + '</h3>' + sync_states(u, t['sync']) + '</div>'
                + t['company_notes'] + '</section>')
    if not fig:
        return '<section class="step" id="' + aid + '">' + head + '<div class="body">' + body + '</div></section>'
    return ('<section class="step" id="' + aid + '">' + head
            + '<div class="grid"><div class="body">' + body + '</div><figure class="fig">' + FIG[fig](u) + '</figure></div></section>')

def lang_block(lang):
    t = T[lang]
    toc = ''.join('<a href="#' + lang + '-' + sid + '"><span>' + str(i + 1) + '</span>' + h + '</a>' for i, (sid, h, _, _) in enumerate(t['s']))
    secs = ''.join(section_html(lang, i + 1, sid, h, body, fig) for i, (sid, h, body, fig) in enumerate(t['s']))
    return ('<article class="lang-block" id="' + lang + '" lang="' + lang + '">'
            '<header class="hero"><div class="eyebrow">Elenco</div><h1>' + esc(t['title']) + '</h1><p class="lead">' + esc(t['lead']) + '</p>'
            '<div class="hero-links"><a class="cta" href="app/">' + esc(t['open']) + '</a><a class="back" href="./#' + lang + '">' + esc(t['back']) + '</a></div></header>'
            '<nav class="toc" aria-label="' + esc(t['toc']) + '"><div class="toc-h">' + esc(t['toc']) + '</div>' + toc + '</nav>'
            + secs +
            '<footer>' + esc(t['footer']) + ' · <a href="app/">' + esc(t['open']) + '</a> · <a href="privacy.html#' + lang + '">' + esc(UI[lang]['privacy']) + '</a> · <a href="terms.html#' + lang + '">' + esc(UI[lang]['terms']) + '</a></footer>'
            '</article>')

CSS = open(__file__.replace('gen_guide.py', 'guide.css'), encoding='utf-8').read()

PAGE = '''<!DOCTYPE html>
<!--
  Визуальная инструкция Elenco. Три языка в одном файле: #en, #es, #ru.
  Без JavaScript показываются все три подряд; со скриптом — один, по адресу (#ru, #es-modes…) или по языку браузера.
  Файл собран скриптом tools/guide/gen_guide.py (стили в tools/guide/guide.css) — правки вносить туда и пересобирать: python3 tools/guide/gen_guide.py guide.html
-->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>How to use Elenco · Cómo usar Elenco · Как пользоваться Elenco</title>
<meta name="description" content="Step-by-step visual guide to Elenco, the free app for learning lines and rehearsing with your theatre company. Guía visual · Инструкция.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=Oswald:wght@500;600;700&family=PT+Serif:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
<style>
__CSS__
</style>
</head>
<body>
<div class="langbar"><a class="home" href="./">Elenco</a><nav aria-label="Language · Idioma · Язык"><a href="#en" data-l="en">EN</a><a href="#es" data-l="es">ES</a><a href="#ru" data-l="ru">RU</a></nav></div>
<main>
__BLOCKS__
</main>
<script>
(function(){
  var LANGS = ['en','es','ru'];
  function pick(){
    var h = (location.hash || '').replace('#','');
    var l = h.split('-')[0];
    if(LANGS.indexOf(l) >= 0) return l;
    try { var s = localStorage.getItem('role-memorizer-lang'); if(LANGS.indexOf(s) >= 0) return s; } catch(e){}
    var n = (navigator.language || 'en').slice(0,2).toLowerCase();
    return LANGS.indexOf(n) >= 0 ? n : 'en';
  }
  function show(){
    var l = pick();
    document.documentElement.classList.add('one');
    document.documentElement.lang = l;
    LANGS.forEach(function(x){ document.getElementById(x).hidden = x !== l; });
    Array.prototype.forEach.call(document.querySelectorAll('.langbar a[data-l]'), function(a){ a.classList.toggle('on', a.getAttribute('data-l') === l); });
    document.title = document.querySelector('#' + l + ' h1').textContent;
    var h = (location.hash || '').replace('#','');
    if(h.indexOf('-') > 0){ var el = document.getElementById(h); if(el) el.scrollIntoView(); }
    else window.scrollTo(0, 0);
  }
  window.addEventListener('hashchange', show);
  show();
})();
</script>
</body>
</html>
'''

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'guide.html'
    blocks = '\n'.join(lang_block(l) for l in ('en', 'es', 'ru'))
    page = PAGE.replace('__CSS__', CSS).replace('__BLOCKS__', blocks)
    open(out, 'w', encoding='utf-8').write(page)
    print('written', out, len(page))
