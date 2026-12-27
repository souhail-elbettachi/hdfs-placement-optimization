import pytest
from chromosome import Chromosome
from compare import capacity_overflow, jain, run_pso
from fitness import FitnessEvaluator
from Genetic_algorithm import GeneticAlgorithm


@pytest.fixture
def evaluateur():
    return FitnessEvaluator([128.0] * 12, [4096] * 4, node_load=[0] * 4, rack_map=[0, 0, 1, 1])


def test_indice_de_jain():
    assert jain([5, 5, 5]) == pytest.approx(1)
    assert jain([9, 0, 0]) == pytest.approx(1 / 3)


def test_depassement_de_capacite():
    assert capacity_overflow([10, 5], [8, 6]) == 2


def test_capacite_depassee_penalisee():
    petit = FitnessEvaluator([128.0], [64, 4096])
    mauvais = petit.evaluate(Chromosome(1, 2, 1, genes=[[0]]))
    assert mauvais < petit.evaluate(Chromosome(1, 2, 1, genes=[[1]]))


def test_ag_respecte_la_replication(evaluateur):
    ag = GeneticAlgorithm(evaluator=evaluateur, num_blocks=12, num_nodes=4, replication=2,
                          pop_size=20, max_generations=15, seed=1)
    meilleur = ag.run(verbose=False)
    assert all(len(set(noeuds)) == 2 for noeuds in meilleur.genes)
    assert ag.best_fitness == evaluateur.evaluate(meilleur)


def test_pso_respecte_la_replication(evaluateur):
    position, _, historique, _, _ = run_pso(evaluateur, 12, 4, 2, n_particles=10, max_iter=15)
    assert all(len(set(noeuds)) == 2 for noeuds in position)
    assert historique == sorted(historique)
