# Script pour initialiser le dépôt et le pousser sur GitHub

# Initialiser git
git init

# Ajouter les fichiers
git add .

# Premier commit
git commit -m "Initial commit: SentinelGuard core scripts and workflows"

# Renommer la branche principale
git branch -M main

# Ajouter le remote (Remplacez l'URL si nécessaire)
git remote add origin https://github.com/jeoram/SentinelGuard.git

echo "Le dépôt est prêt. Vous pouvez maintenant créer le dépôt 'SentinelGuard' sur GitHub et lancer :"
echo "git push -u origin main"
