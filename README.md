# 🎲 Simulateur de Dé Interactif

Une application Python moderne et immersive pour simuler des lancers de dés avec interface graphique, animations visuelles et effets sonores.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Stable-brightgreen.svg)

## ✨ Fonctionnalités

### 🎮 **Simulation de Dés**
- **Types de dés multiples** : D6, D10, D20, D100
- **Lancers multiples** : Jusqu'à 10 dés simultanément
- **Simulation automatique** avec contrôle de vitesse
- **Statistiques en temps réel** (moyenne, médiane, écart-type, min, max)

### 🎨 **Interface Graphique**
- **Interface moderne** avec Tkinter
- **Animations visuelles** des dés qui tournent
- **Faces de dés réalistes** avec caractères Unicode
- **Contrôles intuitifs** et panneau de configuration

### 🔊 **Effets Sonores**
- **Son de lancer** : Bruit réaliste de roulement
- **Son de résultat** : Ding harmonieux
- **Son de victoire** : Arpège pour résultats spéciaux
- **Contrôle du volume** et activation/désactivation

### 📊 **Visualisations**
- **Histogramme** de distribution des résultats
- **Graphique de tendance** avec moyenne cumulative
- **Comparaison théorique** avec les probabilités
- **Statistiques complètes** en temps réel

## 🚀 Installation

### Prérequis
- Python 3.8 ou supérieur
- Système Linux avec `aplay` (pour les sons)

### Installation des dépendances

#### Option 1 : Via le gestionnaire de paquets système (recommandé)
```bash
# Sur Ubuntu/Debian
sudo apt install python3-matplotlib python3-numpy python3-tk

# Sur Fedora/CentOS
sudo dnf install python3-matplotlib python3-numpy python3-tkinter
```

#### Option 2 : Via pip
```bash
pip install matplotlib numpy
```

### Lancement de l'application
```bash
git clone <votre-repo>
cd "simulation Dice"
python3 main.py
```

## 🎮 Guide d'utilisation

### Interface principale

#### 🎲 **Panneau de Contrôle (Gauche)**
1. **Configuration des Dés**
   - Sélectionnez le type de dé (D6, D10, D20, D100)
   - Choisissez le nombre de dés à lancer (1-10)
   - Définissez le nombre de lancers souhaité (1-10000)

2. **Boutons de Contrôle**
   - **🎲 Lancer les Dés** : Lance une fois avec animation
   - **⚡ Simulation Automatique** : Lance automatiquement
   - **🗑️ Effacer** : Remet à zéro tous les résultats

3. **Contrôles Avancés**
   - **Vitesse de simulation** : Ajustez la rapidité (1-10)
   - **🔊 Audio** : Activez/désactivez les sons
   - **Volume** : Contrôlez le niveau sonore (0-100%)

4. **Zone d'Animation**
   - Visualisez les dés qui tournent en temps réel
   - Affichage des faces finales avec points Unicode

#### 📈 **Panneau de Visualisation (Droite)**
1. **Graphiques**
   - Histogramme de distribution des résultats
   - Graphique de tendance avec moyenne cumulative
   - Ligne théorique pour comparaison

2. **Statistiques**
   - Total des lancers
   - Moyenne, médiane, écart-type
   - Valeurs min et max

### 🎵 **Effets Sonores**

#### Types de sons
- **🎲 Roulement** : Joué au début de chaque lancer
- **🔔 Résultat** : Joué à la fin de chaque lancer
- **🎉 Victoire** : Joué pour les résultats spéciaux :
  - Doubles, triples, etc. (même valeur)
  - Résultats maximaux (tous les dés au max)
  - Résultats minimaux (tous les dés à 1)

#### Contrôles audio
- Case à cocher pour activer/désactiver
- Slider de volume pour ajuster l'intensité
- Sons synchronisés avec l'animation

## 🎯 Cas d'usage

### 🎲 **Jeux de Société**
- Simulation de lancers pour tester des stratégies
- Analyse des probabilités de différents dés
- Test de générateurs aléatoires

### 📚 **Apprentissage**
- Démonstration des lois des probabilités
- Visualisation de la convergence vers la moyenne théorique
- Compréhension des distributions statistiques

### 🔬 **Analyse Statistique**
- Test de générateurs de nombres aléatoires
- Validation de modèles probabilistes
- Simulation de processus stochastiques

## 🛠️ Technologies Utilisées

- **Python 3.8+** : Langage principal
- **Tkinter** : Interface graphique intégrée
- **Matplotlib** : Visualisations et graphiques
- **NumPy** : Calculs statistiques et probabilistes
- **Wave** : Génération et lecture de fichiers audio
- **Threading** : Gestion des animations et sons

## 📁 Structure du Projet

```
simulation Dice/
├── main.py              # Application principale
├── requirements.txt     # Dépendances Python
└── README.md           # Documentation
```

## 🎨 Fonctionnalités Avancées

### 🎲 **Animation des Dés**
- Rotation fluide avec 20 frames d'animation
- Ralentissement progressif vers le résultat final
- Affichage des faces avec caractères Unicode (●)
- Support visuel pour tous les types de dés

### 🔊 **Système Audio**
- Génération programmatique des sons
- Pas de fichiers audio externes nécessaires
- Sons réalistes créés avec des algorithmes
- Nettoyage automatique des fichiers temporaires

### 📊 **Statistiques Avancées**
- Calcul en temps réel de toutes les métriques
- Comparaison avec les valeurs théoriques
- Visualisation de la convergence statistique
- Support pour des milliers de lancers

## 🐛 Résolution de Problèmes

### Problèmes Audio
```bash
# Vérifier que aplay est installé
which aplay

# Installer aplay si nécessaire
sudo apt install alsa-utils
```

### Problèmes d'Affichage
```bash
# Vérifier que tkinter est installé
python3 -c "import tkinter"

# Installer tkinter si nécessaire
sudo apt install python3-tk
```

### Problèmes de Performance
- Réduisez le nombre de lancers pour les simulations automatiques
- Fermez d'autres applications pour libérer de la mémoire
- Utilisez des types de dés plus petits (D6 au lieu de D100)

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :
- Signaler des bugs
- Proposer de nouvelles fonctionnalités
- Améliorer la documentation
- Optimiser le code

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier LICENSE pour plus de détails.

## 🎉 Remerciements

- Merci à la communauté Python pour les excellentes bibliothèques
- Inspiration des jeux de société classiques
- Support de la communauté open source

---

## 🎉 Auteur
NDEUNA NGANA OUSMAN SINCLAIR




**Profitez de votre simulation de dés interactive ! 🎲🎵📊**