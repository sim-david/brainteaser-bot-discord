# Brainteaser Discord Bot

Un petit bot Discord qui envoie chaque jour un brainteaser (énigme) dans un canal spécifique. La réponse est cachée grâce au format Discord ||spoiler||.

### 📌 Fonctionnalités

- Envoi quotidien d’un brainteaser via l’API API Ninjas
- Réponse masquée en spoiler Discord (||Réponse||)
- Compatible avec n’importe quel serveur Discord
- Possibilité de test immédiat d’envoi pour vérifier le fonctionnement

### 🛠️ Technologies et librairies

- Python 3.14+
- **discord.py :** *pour interagir avec l’API Discord*
- **python-dotenv :** *pour gérer les clés et tokens via .env*
- **requests :** *pour interroger l’API Ninjas*
- **APScheduler :** *pour planifier l’envoi quotidien*

### ⚙️ Configuration
1. Variables d’environnement

    Créer un fichier .env à la racine du projet :
```bash
DISCORD_TOKEN=ton_token_discord
API_NINJAS_KEY=ta_cle_api_ninjas
CHANNEL_ID=123456789012345678
```

2. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 🚀 Lancer le bot localement
```bash
python bot.py
```

- Vérifie les logs pour t’assurer que le bot est connecté.
- Le bot enverra un message dans le canal spécifié (CHANNEL_ID) à l’heure programmée.

### 🌐 Hébergement

KataBump – hébergement gratuit pour bots Discord en Python

### Authors

- [@sim-david](https://github.com/sim-david)
