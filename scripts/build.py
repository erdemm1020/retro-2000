"""Génère icônes, sons, CSS et logo.  Usage : python3 scripts/build.py"""
import json, math, struct, wave, zlib, pathlib, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
for d in ('icons', 'sounds', 'src'):
    (ROOT/d).mkdir(exist_ok=True)

# ---------- icônes 16x16 (dessins originaux) ----------
def r(x, y, w, h, c): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'
def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" shape-rendering="crispEdges">{body}</svg>\n'
K, G, D, W, Y, YL, N = '#000000', '#808080', '#404040', '#ffffff', '#c8a830', '#ffe890', '#0a246a'

def page(extra=''):
    return (r(3,1,8,1,G) + r(2,1,1,14,G) + r(3,14,11,1,K) + r(13,4,1,11,K) + r(3,2,8,12,W)
            + r(11,4,2,10,W) + r(11,1,1,3,K) + r(12,2,1,1,K) + r(13,3,1,1,K) + r(11,4,2,1,K)
            + r(11,2,1,2,'#d4d0c8') + r(12,3,1,1,'#d4d0c8') + extra)
def lines(c, ys=(5,7,9,11)): return ''.join(r(4,y,7 if i % 2 == 0 else 5,1,c) for i, y in enumerate(ys))

GLYPHS = {  # lettres 3x5
 'J':'001001001101111','S':'111100111001111','T':'111010010010010','P':'111101111100100',
 'Y':'101101010010010','C':'111100100100111','M':'101111111101101','H':'101101111101101',
 'V':'101101101101010','R':'110101110101101','G':'111100101101111',
}
def text(s, color):
    out, x0 = '', 8 - (len(s)*4 - 1)//2
    for i, ch in enumerate(s):
        for j, bit in enumerate(GLYPHS[ch]):
            if bit == '1': out += r(x0 + i*4 + j % 3, 7 + j//3, 1, 1, color)
    return out
def label(s, bg): return page(r(3,6,10,7,bg) + text(s, W))

def folder(open_=False):
    back = r(1,3,6,1,Y) + r(1,4,13,10,Y) + r(2,4,4,1,YL) + r(14,5,1,9,K) + r(2,14,13,1,K)
    if not open_:
        return back + r(2,6,12,8,YL) + r(2,6,12,1,W)
    return back + r(2,5,11,2,W) + r(3,7,13,1,Y) + r(3,8,12,6,YL) + r(2,10,1,4,YL) + r(15,8,1,3,K)

ICONS = {
 'file': page(), 'text': page(lines(G)), 'folder': folder(), 'folder-open': folder(True),
 'computer': r(1,1,14,10,K) + r(2,2,12,8,'#d4d0c8') + r(3,3,10,6,'#3a6ea5') + r(3,3,10,1,N)
             + r(6,11,4,2,G) + r(3,13,10,2,'#d4d0c8') + r(3,15,10,1,K),
 'js': label('JS', '#808000'), 'ts': label('TS', N), 'py': label('PY', '#008000'),
 'c': label('C', '#800000'), 'md': label('M', D), 'vue': label('V', '#008080'),
 'rs': label('R', '#804000'), 'go': label('G', '#008080'),
 'html': page(r(4,5,8,8,'#3a6ea5') + r(6,5,4,8,'#008080') + r(4,8,8,2,'#008000')),
 'css': page(r(4,5,4,4,'#ff0000') + r(8,5,4,4,'#00a000') + r(4,9,4,4,'#0000ff') + r(8,9,4,4,'#c8a830')),
 'json': page(''.join(r(x,y,1,1,N) for x,y in [(6,5),(5,6),(5,7),(4,8),(5,9),(5,10),(6,11),(9,5),(10,6),(10,7),(11,8),(10,9),(10,10),(9,11)])),
 'image': page(r(4,5,8,8,'#80c0ff') + r(5,6,2,2,'#ffff00') + r(4,11,8,2,'#008000') + r(7,10,3,1,'#008000') + r(8,9,1,1,'#008000')),
 'zip': folder() + r(7,4,2,10,G) + ''.join(r(7 + i % 2, 4+i, 1, 1, K) for i in range(10)),
 'config': page(r(6,6,4,6,G) + r(5,7,6,4,G) + r(7,5,2,8,G) + r(4,8,8,2,G) + r(7,8,2,2,W)),
 'shell': r(1,2,14,12,'#d4d0c8') + r(15,2,1,13,K) + r(1,14,14,1,K) + r(2,3,12,2,N) + r(2,5,12,8,K)
          + r(3,7,1,1,W) + r(4,8,1,1,W) + r(3,9,1,1,W) + r(6,10,3,1,W),
}
for name, body in ICONS.items():
    (ROOT/f'icons/{name}.svg').write_text(svg(body))

EXT = {'js':'js cjs mjs jsx', 'ts':'ts tsx mts cts', 'py':'py pyw ipynb', 'c':'c h cpp hpp cc cs java',
 'md':'md mdx', 'vue':'vue', 'rs':'rs', 'go':'go', 'html':'html htm xml svg', 'css':'css scss sass less',
 'json':'json jsonc', 'image':'png jpg jpeg gif bmp ico webp', 'zip':'zip tar gz 7z rar vsix jar',
 'config':'yml yaml toml ini cfg conf env lock', 'shell':'sh bash zsh bat cmd ps1 exe',
 'text':'txt log csv pdf doc docx'}
# VS Code associe souvent le langage avant l'extension
LANG = {'js':'javascript javascriptreact', 'ts':'typescript typescriptreact', 'py':'python',
 'c':'c cpp csharp java', 'md':'markdown', 'vue':'vue', 'rs':'rust', 'go':'go', 'html':'html xml',
 'css':'css scss less', 'json':'json jsonc', 'config':'yaml toml ini properties dotenv',
 'shell':'shellscript bat powershell', 'text':'plaintext log'}
icon_theme = {
 'iconDefinitions': {n: {'iconPath': f'./{n}.svg'} for n in ICONS},
 'file': 'file', 'folder': 'folder', 'folderExpanded': 'folder-open',
 'rootFolder': 'computer', 'rootFolderExpanded': 'computer',
 'fileExtensions': {e: n for n, s in EXT.items() for e in s.split()},
 'fileNames': {'.gitignore':'config', '.vscodeignore':'config', 'dockerfile':'config', 'makefile':'config'},
 'languageIds': {l: n for n, s in LANG.items() for l in s.split()},
}
(ROOT/'icons/retro-2000-icon-theme.json').write_text(json.dumps(icon_theme, indent=2))

# ---------- sons synthétisés (originaux) ----------
RATE = 22050
def sound(name, notes, length):
    buf = [0.0] * int(RATE * length)
    for freq, start, dur in notes:
        for i in range(int(RATE * dur)):
            k = int(RATE * start) + i
            if k >= len(buf): break
            t = i / RATE
            env = min(1, t / 0.02) * math.exp(-3 * t / dur) * min(1, (dur - t) / 0.03)
            buf[k] += env * (math.sin(2*math.pi*freq*t) + 0.3*math.sin(4*math.pi*freq*t))
    peak = max(map(abs, buf))
    with wave.open(str(ROOT/f'sounds/{name}.wav'), 'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(RATE)
        f.writeframes(b''.join(struct.pack('<h', int(v / peak * 14000)) for v in buf))
sound('startup', [(311,0,1.4),(466,.18,1.3),(622,.36,1.2),(784,.60,1.4),(932,.60,1.4)], 2.1)
sound('success', [(659,0,.25),(988,.12,.45)], .6)
sound('error',   [(220,0,.5),(233,0,.5),(110,0,.5)], .5)

# ---------- CSS (réglage custom-ui-style.stylesheet) ----------
def bevel(a, b, c, d):
    return f'inset -1px -1px 0 {a}, inset 1px 1px 0 {b}, inset -2px -2px 0 {c}, inset 2px 2px 0 {d} !important'
FACE = '#d4d0c8'
RAISED, WINDOW = bevel(D, W, G, FACE), bevel(D, FACE, G, W)
SUNKEN = bevel(W, G, FACE, D)
UP = f'inset -1px -1px 0 {G}, inset 1px 1px 0 {W} !important'
DOWN = f'inset -1px -1px 0 {W}, inset 1px 1px 0 {G} !important'
CAPTION = 'linear-gradient(to right, #0a246a, #a6caf0) !important'
IMP = ' !important'
def data(s): return 'url("data:image/svg+xml,' + urllib.parse.quote(s.strip()) + '")'
def arrow(points):
    return data(f'<svg xmlns="http://www.w3.org/2000/svg" width="8" height="8" shape-rendering="crispEdges"><path d="{points}" fill="black"/></svg>')
ARROWS = {'up':'M3 2h1v1h1v1h1v1h1v1H0V5h1V4h1V3h1z', 'down':'M0 2h7v1H6v1H5v1H4v1H3V5H2V4H1V3H0z',
          'left':'M5 0v7H4V6H3V5H2V4H1V3h1V2h1V1h1V0z', 'right':'M2 0h1v1h1v1h1v1h1v1H5v1H4v1H3v1H2z'}
LOGO = data('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 200">'
 '<g shape-rendering="crispEdges"><path fill="#000" d="M112 14h96v74h-96z"/><path fill="#d4d0c8" d="M114 16h92v70h-92z"/>'
 '<path fill="#0a246a" d="M122 24h76v52h-76z"/><path fill="#fff" d="M130 34h4v4h4v4h4v4h-4v4h-4v4h-4v-4h4v-4h4v-4h-4v-4h-4z"/><path fill="#ffd23d" d="M148 58h24v4h-24z"/></g>'
 '<g shape-rendering="crispEdges">'
 '<path fill="#808080" d="M148 88h24v10h-24z"/><path fill="#d4d0c8" d="M118 98h84v10h-84z"/><path fill="#404040" d="M118 108h84v2h-84z"/></g>'
 '<text x="160" y="154" text-anchor="middle" font-family="Tahoma,sans-serif" font-size="36" font-weight="bold" fill="#fff">Rétro 2000</text>'
 '<text x="160" y="180" text-anchor="middle" font-family="Tahoma,sans-serif" font-size="14" fill="#d4d0c8">Professionnel</text></svg>')

css = {
 # police d'interface
 '&, & .monaco-hover, & .monaco-menu, & .quick-input-widget, & .monaco-dialog-box, & input, & button, & select, & textarea:not(.inputarea):not(.xterm-helper-textarea)':
   {'font-family': "Tahoma, 'DejaVu Sans Condensed', 'DejaVu Sans', Verdana, sans-serif" + IMP},
 # coins carrés
 '& *:not([type="radio"]), & *::before, & *::after': {'border-radius': '0' + IMP},
 # barres de titre bleues
 '& .part.titlebar': {'background': CAPTION},
 '& .part.titlebar.inactive': {'background': 'linear-gradient(to right, #808080, #c0c0c0)' + IMP},
 '& .part.titlebar .window-title': {'font-weight': 'bold'},
 '& .part.sidebar > .composite.title, & .part.auxiliarybar > .composite.title .title-label':
   {'background': CAPTION},
 '& .part.sidebar > .composite.title *, & .part.auxiliarybar > .composite.title .title-label *':
   {'color': W + IMP},
 '& .part.sidebar > .composite.title .action-label': {'background-color': FACE + IMP, 'color': K + IMP, 'box-shadow': RAISED},
 '& .quick-input-titlebar, & .monaco-dialog-box .dialog-toolbar-row': {'background': CAPTION, 'color': W + IMP},
 # boutons
 '& .monaco-button, & .command-center-center': {'box-shadow': RAISED, 'border': 'none' + IMP},
 '& .monaco-button:active': {'box-shadow': SUNKEN},
 '& .monaco-button:focus': {'outline': '1px dotted #000' + IMP, 'outline-offset': '-5px' + IMP},
 # champs creux
 '& .monaco-inputbox, & .monaco-select-box, & .monaco-custom-toggle.monaco-checkbox, & .suggest-input-container':
   {'box-shadow': SUNKEN, 'border': 'none' + IMP},
 '& .monaco-inputbox, & .suggest-input-container': {'padding': '2px'},
 # fenêtres flottantes, menus, infobulles
 '& .monaco-menu-container > .monaco-scrollable-element, & .context-view .monaco-menu, & .quick-input-widget, & .editor-widget.find-widget, & .suggest-widget, & .notification-toast, & .monaco-dialog-box':
   {'box-shadow': WINDOW, 'border': 'none' + IMP, 'padding': '3px'},
 '& .monaco-hover': {'background': '#ffffe1' + IMP, 'border': '1px solid #000' + IMP, 'box-shadow': '2px 2px 2px #00000060' + IMP},
 '& .monaco-menu .action-item.focused > .action-menu-item': {'background': N + IMP, 'color': W + IMP},
 '& .monaco-menu .action-item.focused > .action-menu-item *': {'color': W + IMP},
 '& .monaco-menu .action-label.separator': {'border-bottom': f'1px solid {W}' + IMP, 'box-shadow': f'0 -1px 0 {G}' + IMP},
 # onglets
 '& .tabs-container > .tab': {'box-shadow': f'inset -1px 0 0 {D}, inset 1px 1px 0 {W}, inset -2px 0 0 {G}' + IMP, 'border': 'none' + IMP},
 '& .tabs-container > .tab.active .label-name': {'font-weight': 'bold'},
 # barre d'état, en-têtes, barres d'outils
 '& .part.statusbar .statusbar-item': {'box-shadow': DOWN, 'margin': '2px 1px'},
 '& .part.statusbar .statusbar-item > a': {'line-height': '18px'},
 '& .pane-header, & .part > .title, & .part.activitybar, & .part.panel': {'box-shadow': UP},
 '& .monaco-action-bar .action-item:not(.disabled) > .action-label.codicon:hover': {'box-shadow': UP},
 '& .part.activitybar .action-item.checked': {'box-shadow': DOWN},
 '& .part.editor .editor-instance': {'box-shadow': SUNKEN},
 # barre de progression en blocs
 '& .monaco-progress-container, & .monaco-progress-container .progress-bit': {'height': '6px' + IMP},
 '& .monaco-progress-container .progress-bit': {'background': f'repeating-linear-gradient(to right, {N} 0 6px, transparent 6px 8px)' + IMP},
 # ascenseurs classiques
 '& .monaco-scrollable-element > .scrollbar': {'background': 'repeating-conic-gradient(#ffffff 0 25%, #d4d0c8 0 50%) 0 0 / 2px 2px' + IMP},
 '& .monaco-scrollable-element > .scrollbar > .slider': {'background': FACE + IMP, 'box-shadow': RAISED},
 '& .monaco-scrollable-element > .scrollbar > .arrow-background': {'background': FACE + IMP, 'box-shadow': RAISED},
 '& .monaco-scrollable-element > .scrollbar > .scra::before': {'content': '""' + IMP, 'display': 'block', 'width': '8px', 'height': '8px'},
 '& .monaco-scrollable-element > .scrollbar > .scra': {'width': '8px' + IMP, 'height': '8px' + IMP},
 # fond d'écran dans l'éditeur vide
 '& .part.editor .editor-group-container.empty': {'background-color': '#3a6ea5' + IMP},
 '& .editor-group-watermark .letterpress': {'background-image': LOGO + IMP, 'width': '100%' + IMP, 'opacity': '1' + IMP},
 '& .editor-group-watermark, & .editor-group-watermark *': {'color': W + IMP},
 '& .editor-group-watermark .monaco-keybinding-key': {'color': K + IMP},
 '& .terminal-initial-hint, & .terminal-initial-hint a, & .terminal-initial-hint span': {'color': '#c0c0c0' + IMP},
}
for name, path in ARROWS.items():
    css[f'& .monaco-scrollable-element > .scrollbar > .scra.codicon-scrollbar-button-{name}::before, & .monaco-scrollable-element > .scrollbar > .scra.codicon-triangle-{name}::before'] = {
        'background': arrow(path) + ' center no-repeat' + IMP}
(ROOT/'src/style.json').write_text(json.dumps(css, indent=2, ensure_ascii=False) + '\n')


# ---------- icône Marketplace 256x256 (PNG sans dépendance) ----------
def png(path, size=32, scale=8):
    px = [[(0x3a,0x6e,0xa5)]*size for _ in range(size)]
    def box(x, y, w, h, c):
        rgb = tuple(bytes.fromhex(c))
        for j in range(y, y+h):
            for i in range(x, x+w): px[j][i] = rgb
    box(4,4,24,19,'000000'); box(5,5,22,17,'d4d0c8'); box(5,5,22,1,'ffffff'); box(5,5,1,17,'ffffff')
    box(7,7,18,13,'0a246a')
    for i, j in enumerate((0,1,2,1,0)): box(9+j*2, 9+i*2, 2, 2, 'ffffff')
    box(17,17,6,2,'ffd23d'); box(13,23,6,3,'808080'); box(6,26,20,3,'d4d0c8'); box(6,29,20,1,'404040')
    raw = b''.join(b'\x00' + b''.join(bytes(c)*scale for c in row) for row in px for _ in range(scale))
    def chunk(tag, data): return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag + data))
    n = size*scale
    path.write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', n, n, 8, 2, 0, 0, 0))
                     + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b''))
png(ROOT/'icon.png')
print('ok', len(ICONS), 'icônes', len(css), 'règles CSS')
