[app]
# Nom affiché sur le téléphone
title = MEZASEQ25

# Nom technique du package
package.name = mezaseq25

# Domaine inversé pour identifier l’app
package.domain = org.mezahseq

# Fichiers inclus dans le build
source.include_exts = py,kv,xlsx

# Modules nécessaires
requirements = python3,kivy,openpyxl

# Orientation (portrait ou landscape)
orientation = portrait

# Permissions Android
android.permissions = WRITE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE

# Version minimale et API cible
android.api = 33
android.minapi = 21

# Écran de chargement (laisser vide si pas d'image)
# icon.filename = %(source.dir)s/data/icon.png
# presplash.filename = %(source.dir)s/data/presplash.png

# Numéro de version
version = 0.1

[buildozer]
log_level = 2
warn_on_root = 1
