const vscode = require('vscode');
const look = require('./look');
const { createPlayer } = require('./sound');

const PATCHER = 'subframe7536.custom-ui-style';
const tr = (en, fr) => (vscode.env.language.startsWith('fr') ? fr : en);

async function ensurePatcher() {
  if (vscode.extensions.getExtension(PATCHER)) return true;
  const install = tr('Install', 'Installer');
  const answer = await vscode.window.showWarningMessage(
    tr('The 3D bevels need the extension "Custom UI Style". Install it?',
       'Les reliefs demandent l’extension « Custom UI Style ». L’installer ?'),
    { modal: true }, install);
  if (answer !== install) return false;
  await vscode.commands.executeCommand('workbench.extensions.installExtension', PATCHER);
  if (vscode.extensions.getExtension(PATCHER)) return true;
  await vscode.window.showInformationMessage(
    tr('Restart VS Code, then run this command again.',
       'Redémarre VS Code, puis relance cette commande.'), { modal: true });
  return false;
}

async function reloadPatcher() {
  try {
    await vscode.commands.executeCommand('custom-ui-style.reload');
  } catch {
    vscode.window.showWarningMessage(
      tr('Restart VS Code, then run "Custom UI Style: Reload".',
         'Redémarre VS Code, puis lance « Custom UI Style: Reload ».'));
  }
}

async function enable(context) {
  const withFonts = tr('Enable with retro fonts', 'Activer avec polices rétro');
  const keepFonts = tr('Enable, keep my fonts', 'Activer, garder mes polices');
  const answer = await vscode.window.showWarningMessage(
    tr('Enable the classic look?', 'Activer l’habillage classique ?'),
    {
      modal: true,
      detail: tr(
        'This changes some user settings (saved so you can restore them). The bevels are added by "Custom UI Style", which modifies VS Code files. VS Code may report a corrupted installation.',
        'Cela change des réglages utilisateur (sauvegardés pour pouvoir les restaurer). Les reliefs sont ajoutés par « Custom UI Style », qui modifie des fichiers de VS Code. VS Code peut signaler une installation corrompue.'),
    },
    withFonts, keepFonts);
  if (!answer || !(await ensurePatcher())) return;
  try {
    const skipped = await look.apply(context.globalState, { fonts: answer === withFonts });
    if (skipped.length) console.warn('Retro 2000, settings skipped:', skipped.join(', '));
  } catch (error) {
    vscode.window.showErrorMessage(`Retro 2000: ${error.message}`);
    return;
  }
  await reloadPatcher();
}

async function disable(context) {
  try {
    await look.restore(context.globalState);
  } catch (error) {
    vscode.window.showErrorMessage(`Retro 2000: ${error.message}`);
    return;
  }
  if (vscode.extensions.getExtension(PATCHER)) await reloadPatcher();
  vscode.window.showInformationMessage(tr('Your settings are restored.', 'Tes réglages sont restaurés.'));
}

function activate(context) {
  const play = createPlayer(context.extensionPath);
  context.subscriptions.push(
    vscode.commands.registerCommand('retro2000.enable', () => enable(context)),
    vscode.commands.registerCommand('retro2000.disable', () => disable(context)),
    vscode.tasks.onDidEndTaskProcess((e) => {
      if (e.exitCode !== undefined) play(e.exitCode === 0 ? 'success' : 'error');
    }),
  );
  // un seul son par session, pas à chaque rechargement de fenêtre
  if (context.globalState.get('session') !== vscode.env.sessionId) {
    context.globalState.update('session', vscode.env.sessionId);
    play('startup');
  }
}

module.exports = { activate };
