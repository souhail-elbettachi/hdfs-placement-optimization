# Optimisation du placement des blocs HDFS

[![tests](https://github.com/souhail-elbettachi/hdfs-placement-optimization/actions/workflows/tests.yml/badge.svg)](https://github.com/souhail-elbettachi/hdfs-placement-optimization/actions/workflows/tests.yml)

Répartition des blocs d'un cluster Hadoop par un algorithme génétique (AG) et par une méthode
inspirée de l'essaim particulaire (PSO), comparés à HDFS par défaut et à HDFS Balancer.

> **Ma version** du projet réalisé en équipe avec Ali Nouar et Mohamed Bakkouri.
> Dépôt d'origine : [Ali9104/hadoop_HDFS_metaheuristique](https://github.com/Ali9104/hadoop_HDFS_metaheuristique).
> L'historique Git conserve les commits de chacun.
>
> **Ma partie :** l'algorithme génétique (chromosome, fitness, sélection, croisement, mutation et boucle
> principale).

## Méthode

Une solution associe à chaque bloc les nœuds qui portent ses répliques. Sa qualité est :

    fitness = 0,5 × équilibre de charge + 0,3 × localité − 0,2 × coût de migration

avec une forte pénalité quand la capacité d'un nœud est dépassée. L'équilibre est mesuré par
l'indice de Jain (1 = charge parfaitement répartie).

## Résultats

**Mesures sur un cluster Hadoop** (5 DataNodes, réplication 1, environ 7 Go) :

| Méthode | Écart-type (Mo) | Indice de Jain |
|---|---|---|
| HDFS par défaut | 446 | 0,9061 |
| HDFS Balancer | 314 | 0,9538 |

**Stress-test simulé** (10 nœuds aux capacités différentes, 2 000 blocs, réplication 3, graine 42) :

| Situation | Écart-type (Mo) | Indice de Jain | Dépassement de capacité (Mo) |
|---|---|---|---|
| Départ | 96 219 | 0,3904 | 198 400 |
| PSO | 8 170 | 0,9888 | 88 576 |
| AG | 15 114 | 0,9627 | 55 424 |

PSO équilibre mieux la charge ; l'AG respecte mieux les capacités, mais il est plus lent (167 s
contre 10 s sur la machine de test). **Aucune des deux méthodes n'atteint ici un placement sans
dépassement.**

![DataNodes du cluster Hadoop utilisé pour les mesures](captures/DataNodes.jpeg)

## Utilisation

    git clone https://github.com/souhail-elbettachi/hdfs-placement-optimization.git
    cd hdfs-placement-optimization
    pip install -r requirements.txt
    python algorithm/Genetic_algorithm.py    # petite démonstration
    python algorithm/compare.py              # comparaison complète, quelques minutes

Tests : `pip install pytest`, puis `python -m pytest`.

## Organisation

| Dossier | Contenu |
|---|---|
| `algorithm/` | AG, PSO, fonction de fitness et comparaison |
| `captures/` | captures du cluster Hadoop |
| `report/` | rapport du projet |
| `tests/` | tests |

## Limites

- L'AG et PSO sont évalués en simulation : leurs placements n'ont pas été appliqués au cluster.
- Les poids de la fitness sont fixés à la main.
- Piste d'amélioration : partir de solutions qui respectent déjà les capacités.
