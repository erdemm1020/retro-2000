// Applique et retire l'habillage classique, en gardant les anciens réglages.
const vscode = require('vscode');
const style = require('./style.json');

const SELECTOR = ".monaco-workbench[class*='retro-2000']";
const STYLESHEET = 'custom-ui-style.stylesheet';
const BACKUP = 'retro2000.backup';
const FIXEDSYS = "'Fixedsys Excelsior', 'Courier New', monospace";

const LOOK = {
  'workbench.colorTheme': 'Retro 2000',
  'workbench.iconTheme': 'retro-2000-icons',
  'workbench.experimental.modernUI': false,
  'window.titleBarStyle': 'custom',
  'window.menuStyle': 'custom',
  'editor.scrollbar.vertical': 'visible',
  'editor.scrollbar.horizontal': 'visible',
  'editor.scrollbar.verticalScrollbarSize': 16,
  'editor.scrollbar.horizontalScrollbarSize': 16,
  'editor.hideCursorInOverviewRuler': true,
};

const FONTS = {
  'editor.fontFamily': FIXEDSYS,
  'editor.fontSize': 16,
  'terminal.integrated.fontFamily': FIXEDSYS,
  'terminal.integrated.fontSize': 16,
};

const read = (key) => vscode.workspace.getConfiguration().inspect(key)?.globalValue;
const write = (key, value) =>
  vscode.workspace.getConfiguration().update(key, value, vscode.ConfigurationTarget.Global);
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);

/** Renvoie la liste des réglages que cette version de VS Code a refusés. */
async function apply(state, { fonts }) {
  const backup = { ...state.get(BACKUP, {}) };
  const skipped = [];
  for (const [key, value] of Object.entries({ ...LOOK, ...(fonts ? FONTS : {}) })) {
    // la valeur d'origine n'est notée qu'une fois, même si on active deux fois
    const previous = key in backup ? backup[key].previous : read(key);
    try {
      await write(key, value);
      backup[key] = { previous: previous ?? null, applied: value };
      await state.update(BACKUP, backup);
    } catch {
      skipped.push(key);
    }
  }
  // en dernier : ce réglage peut déclencher un rechargement de la fenêtre
  await write(STYLESHEET, { ...read(STYLESHEET), [SELECTOR]: style });
  return skipped;
}

async function restore(state) {
  for (const [key, { previous, applied }] of Object.entries(state.get(BACKUP, {}))) {
    // un réglage modifié depuis par la personne n'est pas touché
    if (!same(read(key), applied)) continue;
    try {
      await write(key, previous ?? undefined);
    } catch {
      /* réglage disparu de cette version */
    }
  }
  await state.update(BACKUP, undefined);
  const sheet = read(STYLESHEET);
  if (sheet && SELECTOR in sheet) {
    const { [SELECTOR]: _, ...others } = sheet;
    await write(STYLESHEET, Object.keys(others).length ? others : undefined);
  }
}

module.exports = { apply, restore, LOOK, FONTS, SELECTOR, STYLESHEET, BACKUP };
