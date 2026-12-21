# Les scripts Python

**Durée du parcours obligatoire : environ 10 minutes.** Apprenez à exécuter un script Python en texte brut et à appeler une fonction depuis un autre fichier Python. Terminez d’abord le guide d’installation distinct. Aucun éditeur supplémentaire n’est nécessaire.

## Parcours obligatoire : scripts et notebooks

Un script `.py` est un fichier texte contenant des instructions Python. Un notebook `.ipynb` contient des cellules de code, du texte Markdown et des résultats enregistrés. Tous deux utilisent le même langage Python et l’environnement du cours.

Pour créer votre propre script `.py`, utilisez l’option **Python File** du Launcher Jupyter, ou créez un fichier texte puis renommez-le avec l’extension `.py`. Vous pouvez aussi utiliser le Bloc-notes Windows ou TextEdit sur macOS en mode **Format > Make Plain Text**. Enregistrez-le en texte brut, et non au format Word ou texte enrichi, avec l’extension `.py`. Vérifiez que le nom ne se termine pas par `.py.txt` ; au besoin, choisissez **All files** dans la fenêtre d’enregistrement du Bloc-notes.

Dans l’explorateur de fichiers de JupyterLab, remontez de votre dossier `English` ou `French` vers `Python Preparation`, ouvrez `Supporting files`, puis `preparation_example.py`. Cet exemple définit `double(number)` puis appelle `print(double(3))`. Vous apprendrez à définir des fonctions dans le notebook 05. Pour le moment, retenez qu’une définition conserve des instructions et qu’un appel les utilise. La courte phrase entre triples guillemets, « Return twice the supplied number. », décrit la fonction : elle renvoie le double du nombre fourni.

Un notebook peut afficher la valeur de sa dernière expression, comme `double(3)`. Un script a besoin de `print(double(3))` pour afficher ce résultat dans le terminal. Une expression sans `print` est évaluée, mais n’est pas automatiquement affichée.

## Démonstration : exécuter dans un terminal

Dans le terminal, placez-vous à la **racine du dossier du cours**, qui contient `pixi.toml` et `pixi.lock`, comme indiqué dans le guide d’installation. Conservez l’organisation des dossiers fournis. Exécutez :

```text
pixi run --locked python "Python Preparation/Supporting files/preparation_example.py"
```

Le résultat est `6`. Chaque exécution démarre un nouveau processus Python. Il n’utilise pas les variables d’un notebook ouvert.

Si vous utilisez un autre environnement approuvé, activez-le puis exécutez plutôt `python "Python Preparation/Supporting files/preparation_example.py"`.

## Démonstration : exécuter depuis un notebook

Créez un notebook temporaire d’entraînement **dans le dossier de la langue choisie, `Python Preparation/English/` ou `Python Preparation/French/`**. Vous pourrez le réutiliser pour l’import ci-dessous. Son dossier de travail est ce dossier. Dans une cellule de code, saisissez puis exécutez :

```python
%run "../Supporting files/preparation_example.py" # Copiez cette ligne, pas les délimiteurs ```python ou ```.
```

`%run` est une commande de notebook/IPython. Elle exécute le script et affiche son résultat, `6`. Par défaut, elle exécute le script avec son propre ensemble de noms, appelé *espace de noms* (*namespace*), puis rend ses variables et fonctions disponibles dans le noyau persistant du notebook. Elle ne démarre pas un nouveau noyau. Une exécution dans le terminal et le noyau d’un notebook ont donc des durées de vie différentes.

## Démonstration : importer et appeler une fonction

Depuis le même notebook d’entraînement, exécutez :

```python
from pathlib import Path
import sys
supporting = Path("../Supporting files").resolve()
if str(supporting) not in sys.path:
    sys.path.insert(0, str(supporting))
import preparation_example
print(preparation_example.double(4))
```

**Configuration du chemin :** les lignes allant de `from pathlib import Path` à `sys.path.insert(...)` indiquent à Python où trouver le dossier partagé sans changer le dossier de travail. Comprenez leur rôle et copiez ou réutilisez ce code. Vous n’avez pas encore besoin de comprendre chaque opération.

**Objectif principal :** `import preparation_example` charge le module depuis le script `.py`, et `preparation_example.double(4)` appelle sa fonction avec un argument et renvoie une valeur. Un import exécute une fois les instructions situées en dehors des fonctions : au premier import, cet exemple affiche aussi `6`, car cet affichage est explicitement demandé dans le module.

Nous appelons ensuite explicitement `double` depuis `preparation_example` : le point indique de quel module vient la fonction, et nous lui transmettons l’argument `4`. Le résultat affiché est `8`. Un nouvel import réutilise normalement le module déjà chargé. Le notebook 04 reprend la même configuration de chemin pour examiner des erreurs dans des scripts importés.

## À vous de jouer - 3.1

Avant toute modification, prévoyez ce qui changerait si vous remplaciez le `3` du dernier appel de `preparation_example.py` par `5`. Enregistrez la modification et relancez la commande du terminal ou `%run`. Rétablissez ensuite `3` et enregistrez. Que se passerait-il si vous tapiez seulement `import preparation_example` après avoir modifié le fichier ?

Essayez avant de consulter **3.1** dans [Solutions.ipynb](Solutions.ipynb). Un module déjà importé dans le noyau ne se met pas automatiquement à jour lorsque son fichier source change. Pour cette préparation, redémarrez le noyau et réexécutez les cellules de configuration du chemin et d’import après avoir modifié un fichier importé. Vous n’avez pas besoin de commandes avancées de rechargement.

Enregistrez tout fichier personnel d’entraînement sous un nom distinct. Vous pouvez maintenant passer au notebook 04. Les exemples suivants ne dépendent pas de la réussite de cette activité.
