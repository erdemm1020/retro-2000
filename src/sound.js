const vscode = require('vscode');
const { execFile } = require('child_process');
const path = require('path');

function commands(file) {
  if (process.platform === 'darwin') return [['afplay', [file]]];
  if (process.platform === 'win32') {
    const quoted = file.replace(/'/g, "''");
    return [['powershell.exe', ['-NoProfile', '-NonInteractive', '-Command',
      `(New-Object System.Media.SoundPlayer '${quoted}').PlaySync()`]]];
  }
  return [['paplay', [file]], ['pw-play', [file]], ['aplay', ['-q', file]]];
}

// essaie chaque lecteur jusqu'au premier qui fonctionne ; reste silencieux sinon
function run([first, ...others]) {
  if (first) execFile(first[0], first[1], (error) => error && run(others));
}

function createPlayer(extensionPath) {
  return (name) => {
    const config = vscode.workspace.getConfiguration();
    if (!config.get('retro2000.sounds') || config.get('workbench.colorTheme') !== 'Retro 2000') return;
    run(commands(path.join(extensionPath, 'sounds', `${name}.wav`)));
  };
}

module.exports = { createPlayer };
