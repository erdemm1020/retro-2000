# Publier Retro 2000

Toutes les commandes se lancent dans le dossier du projet.

## 1. Créer l'éditeur (une seule fois)
1. Ouvrir <https://marketplace.visualstudio.com/manage> et se connecter avec un compte Microsoft.
2. **Create publisher**. **ID** (définitif) : `erdemm1020`. Nom affiché : `erdem`.
3. Si l'ID est pris, en choisir un autre et relancer `scripts/configure.py` avec celui-ci.

## 2. Mettre le code en ligne sur GitHub (recommandé)
Nécessaire pour afficher les captures d'écran sur la page de l'extension.
1. Créer un dépôt **public** vide sur <https://github.com/new>, nommé `retro-2000`.
2. Dans le terminal :

       python3 scripts/configure.py erdemm1020 https://github.com/erdemm1020/retro-2000
       git init -b main
       git add .
       git commit -m "Retro 2000 1.0.0"
       git remote add origin https://github.com/erdemm1020/retro-2000.git
       git push -u origin main

Avant le commit, vérifier avec `git config user.email` l'adresse qui sera visible publiquement.

Sans GitHub : `python3 scripts/configure.py erdemm1020`.

## 3. Fabriquer le paquet

    npx @vscode/vsce package

## 4. Publier à la main (sans jeton)
1. Retourner sur <https://marketplace.visualstudio.com/manage>, choisir l'éditeur.
2. **New extension** → **Visual Studio Code**.
3. Déposer `retro-2000-1.0.0.vsix`.
4. Attendre la fin de la vérification (quelques minutes).

La page sera : `https://marketplace.visualstudio.com/items?itemName=erdemm1020.retro-2000`

## 5. Mettre à jour
Augmenter `version` dans `package.json`, compléter `CHANGELOG.md`, refaire l'étape 3,
puis sur la page de gestion : menu `…` de l'extension → **Update**.

## Option : publication automatique
1. Page de gestion → **Trusted Publishing** → **Create** : compte GitHub, dépôt `retro-2000`,
   workflow `publish.yml`.
2. Sur GitHub : onglet **Actions** → **publish** → **Run workflow**.

Les jetons d'accès Azure DevOps globaux sont retirés le 1er décembre 2026 : ne pas compter dessus.

## Avant de publier : vérifier
- [ ] Installer le `.vsix` et essayer **Activer** puis **Désactiver**.
- [ ] Essayer sur Windows et Linux (non testés à ce jour).
