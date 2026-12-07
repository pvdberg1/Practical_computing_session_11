import unittest

from exercise_1 import Individual, interact


class SimulationTests(unittest.TestCase):
    def test_interaction_fitness(self):
        cooperator = Individual("cooperate")
        defector = Individual("defect")
        population = [cooperator, defector]

        interact(cooperator, population, 0)
        interact(defector, population, 0)

        self.assertEqual(cooperator.fitness, 0)
        self.assertEqual(defector.fitness, 3)

    def test_same_strategy_interactions(self):
        for strategy, expected_fitness in [("cooperate", 2), ("defect", 1)]:
            population = [Individual(strategy), Individual(strategy)]
            for individual in population:
                interact(individual, population, 1)
                self.assertEqual(individual.fitness, expected_fitness)

if __name__ == "__main__":
    unittest.main()
