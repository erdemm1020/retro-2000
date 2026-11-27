// Test dans un vrai VS Code (profil jetable) : activation puis restauration des réglages.
const vscode = require('vscode');
const assert = require('assert');
const look = require('../src/look');

exports.run = async () => {
  const memory = new Map();
  const state = { get: (k, d) => memory.get(k) ?? d, update: async (k, v) => void memory.set(k, v) };
  const read = (k) => vscode.workspace.getConfiguration().inspect(k)?.globalValue;
  const write = (k, v) => vscode.workspace.getConfiguration().update(k, v, vscode.ConfigurationTarget.Global);
  await write('editor.fontSize', 12);
  await write(look.STYLESHEET, { '.autre': { color: 'red' } });

  const skipped = await look.apply(state, { fonts: true });
  console.log('RESULT skipped', JSON.stringify(skipped));
  assert.strictEqual(read('editor.fontSize'), 16);
  assert.ok(read(look.STYLESHEET)[look.SELECTOR]);
  assert.ok(read(look.STYLESHEET)['.autre']);
  await look.apply(state, { fonts: true }); // deux fois : la sauvegarde d'origine reste
  await write('editor.scrollbar.vertical', 'auto'); // changé par la personne : à garder

  await look.restore(state);
  assert.strictEqual(read('editor.fontSize'), 12);
  assert.strictEqual(read('editor.fontFamily'), undefined);
  assert.strictEqual(read('workbench.colorTheme'), undefined);
  assert.strictEqual(read('editor.scrollbar.vertical'), 'auto');
  assert.deepStrictEqual(read(look.STYLESHEET), { '.autre': { color: 'red' } });
  console.log('RESULT ok');
};
