# Retro 2000

The desktop of the early 2000s in VS Code: grey 3D controls, blue title bars, pixel file icons.

**[Français plus bas](#français)**

![Retro 2000 editor](images/editor.png)

![Retro 2000 desktop](images/desktop.png)

## Features
- **Color theme**: light, classic system colors, balanced syntax highlighting.
- **File icon theme**: original pixel icons.
- **Sounds** (off by default): startup, task succeeded, task failed.
- **Classic look** (optional): 3D buttons, scrollbars with arrows, sunken fields, yellow tooltips, desktop wallpaper.

## Install

### 1. Install the extension (all systems)
1. Open VS Code.
2. Open Extensions: `Ctrl+Shift+X` (Windows, Linux) or `Cmd+Shift+X` (macOS).
3. Search **Retro 2000**, then select **Install**. Not listed yet? Download the `.vsix` from
   [Releases](https://github.com/erdemm1020/retro-2000/releases/latest), then `…` → **Install from VSIX…**
4. Choose the color theme: `Ctrl+K Ctrl+T` / `Cmd+K Cmd+T`, then **Retro 2000**.
5. Choose the icons: Command Palette (`Ctrl+Shift+P` / `Cmd+Shift+P`) → **Preferences: File Icon Theme** → **Retro 2000**.

From a `.vsix` file instead: Extensions view → `…` → **Install from VSIX…**

That is enough for colors and icons. Steps 2 to 4 are optional.

### 2. Retro fonts (optional)
The editor can use **Fixedsys Excelsior**. Download `FSEX302.ttf` from
[kika/fixedsys](https://github.com/kika/fixedsys/releases), then:

| System | Steps |
|---|---|
| Windows | Right-click the file → **Install**. |
| macOS | Double-click the file → **Install** in Font Book. |
| Linux | `mkdir -p ~/.local/share/fonts && cp FSEX302.ttf ~/.local/share/fonts/ && fc-cache -f` |

Then quit VS Code completely and open it again. Without this font, Courier New or a monospace font is used.
The interface uses Tahoma when your system has it, otherwise DejaVu Sans or Verdana.

### 3. Classic look (optional)
VS Code themes can only change colors. The 3D bevels need
[Custom UI Style](https://marketplace.visualstudio.com/items?itemName=subframe7536.custom-ui-style),
a third-party extension that **modifies VS Code's own files**. Use it at your own discretion.

**Prepare your system**

- **Windows**: the "User" installer works as is. With a "System" installation (in `Program Files`),
  start VS Code once with **Run as administrator** for step 3 below.
- **macOS**: VS Code must be in `Applications`. If you get a permission error, allow it in
  System Settings → Privacy & Security → App Management, or run
  `sudo chown -R $(whoami) "/Applications/Visual Studio Code.app"`.
- **Linux**: use the `.deb` or `.rpm` package, then give yourself write access:
  `sudo chown -R $(whoami) /usr/share/code`. Snap and Flatpak installations are read-only,
  so the classic look does not work with them.

**Enable it**

1. Command Palette → **Retro 2000: Enable Classic Look**.
2. Choose **with retro fonts** or **keep my fonts**.
3. Accept the installation of Custom UI Style if asked. If VS Code asks you to restart, restart and run step 1 again.
4. Quit VS Code completely (`Cmd+Q` on macOS) and open it again.

A "corrupted installation" warning can appear: it is caused by the modified files.
After each VS Code update, run **Custom UI Style: Reload**.

**Scrollbar arrows (manual)**: VS Code does not let extensions write these settings. To get the arrows,
run **Preferences: Open User Settings (JSON)** and add:

```json
"editor.scrollbar.verticalHasArrows": true,
"editor.scrollbar.horizontalHasArrows": true,
"editor.scrollbar.arrowSize": 16,
"editor.overviewRulerLanes": 0
```

VS Code may underline them as unknown settings; they still work (checked on VS Code 1.148).
Remove these lines to undo.

### 4. Sounds (optional)
Settings → search `retro2000.sounds` → tick the box.
Linux needs `paplay`, `pw-play` or `aplay`.

## Uninstall
1. Command Palette → **Retro 2000: Disable Classic Look** (restores your previous settings).
2. Optional: **Custom UI Style: Rollback** (restores VS Code's original files), then uninstall that extension.
3. Uninstall **Retro 2000**.

Run step 1 **before** uninstalling: an uninstalled extension cannot restore settings.

## What the classic look changes
`workbench.colorTheme`, `workbench.iconTheme`, `workbench.experimental.modernUI`,
`window.titleBarStyle`, `window.menuStyle`, `editor.scrollbar.vertical`, `editor.scrollbar.horizontal`, both scrollbar sizes,
`editor.hideCursorInOverviewRuler`, `custom-ui-style.stylesheet`, and with retro fonts
`editor.fontFamily`, `editor.fontSize`, `terminal.integrated.fontFamily`, `terminal.integrated.fontSize`.

---

## Français

Le bureau du début des années 2000 dans VS Code : boutons gris en relief, barres bleues, icônes en pixels.

### 1. Installer l'extension (tous systèmes)
1. Ouvrir VS Code.
2. Ouvrir les extensions : `Ctrl+Maj+X` (Windows, Linux) ou `Cmd+Maj+X` (macOS).
3. Chercher **Retro 2000**, puis **Installer**. Pas encore listée ? Télécharger le `.vsix` dans les
   [Releases](https://github.com/erdemm1020/retro-2000/releases/latest), puis `…` → **Installer à partir d'un VSIX…**
4. Choisir le thème de couleurs : `Ctrl+K Ctrl+T` / `Cmd+K Cmd+T`, puis **Retro 2000**.
5. Choisir les icônes : palette de commandes (`Ctrl+Maj+P` / `Cmd+Maj+P`) → **Préférences : Thème d'icône de fichier** → **Retro 2000**.

Depuis un fichier `.vsix` : vue Extensions → `…` → **Installer à partir d'un VSIX…**

Cela suffit pour les couleurs et les icônes. Les étapes 2 à 4 sont facultatives.

### 2. Police rétro (facultatif)
Télécharger `FSEX302.ttf` depuis [kika/fixedsys](https://github.com/kika/fixedsys/releases), puis :

| Système | Étapes |
|---|---|
| Windows | Clic droit sur le fichier → **Installer**. |
| macOS | Double-clic sur le fichier → **Installer** dans Livre des polices. |
| Linux | `mkdir -p ~/.local/share/fonts && cp FSEX302.ttf ~/.local/share/fonts/ && fc-cache -f` |

Quitter complètement VS Code et le rouvrir.

### 3. Habillage classique (facultatif)
Un thème VS Code ne change que les couleurs. Les reliefs demandent l'extension tierce
**Custom UI Style**, qui **modifie les fichiers de VS Code**. À utiliser en connaissance de cause.

**Préparer le système**

- **Windows** : avec l'installateur « User », rien à faire. Avec l'installation « System »
  (dans `Program Files`), lancer VS Code une fois **en tant qu'administrateur**.
- **macOS** : VS Code doit être dans `Applications`. En cas d'erreur de droits, l'autoriser dans
  Réglages Système → Confidentialité et sécurité → Gestion des apps, ou lancer
  `sudo chown -R $(whoami) "/Applications/Visual Studio Code.app"`.
- **Linux** : utiliser le paquet `.deb` ou `.rpm`, puis `sudo chown -R $(whoami) /usr/share/code`.
  Les versions Snap et Flatpak sont en lecture seule : l'habillage n'y fonctionne pas.

**Activer**

1. Palette de commandes → **Retro 2000 : Activer l'habillage classique**.
2. Choisir **avec polices rétro** ou **garder mes polices**.
3. Accepter l'installation de Custom UI Style. Si un redémarrage est demandé, redémarrer puis refaire l'étape 1.
4. Quitter complètement VS Code (`Cmd+Q` sur macOS) et le rouvrir.

Un message « installation corrompue » peut apparaître : il vient des fichiers modifiés.
Après chaque mise à jour de VS Code, lancer **Custom UI Style: Reload**.

**Flèches des ascenseurs (à la main)** : VS Code interdit aux extensions d'écrire ces réglages.
Lancer **Préférences : Ouvrir les paramètres utilisateur (JSON)** et ajouter :

```json
"editor.scrollbar.verticalHasArrows": true,
"editor.scrollbar.horizontalHasArrows": true,
"editor.scrollbar.arrowSize": 16,
"editor.overviewRulerLanes": 0
```

VS Code peut les souligner comme inconnus ; ils fonctionnent (vérifié avec VS Code 1.148).
Supprimer ces lignes pour annuler.

### 4. Sons (facultatif)
Réglages → chercher `retro2000.sounds` → cocher.

### Désinstaller
1. **Retro 2000 : Désactiver l'habillage classique** (restaure les réglages précédents).
2. Facultatif : **Custom UI Style: Rollback**, puis désinstaller cette extension.
3. Désinstaller **Retro 2000**.

Faire l'étape 1 **avant** de désinstaller.

---

Retro 2000 is an independent project, not affiliated with or endorsed by Microsoft. All icons,
artwork and sounds are original. No font is bundled. The classic look has been checked on macOS
only; Windows and Linux feedback is welcome.
