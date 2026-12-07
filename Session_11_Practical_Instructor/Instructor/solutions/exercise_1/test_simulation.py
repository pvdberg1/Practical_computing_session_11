import unittest

from exercise_1 import Individual, interact


class SimulationTests(unittest.TestCase):
    def check_fitness(self, strategy, partner_strategy, expected_fitness):
        individual = Individual(strategy)
        population = [individual, Individual(partner_strategy)]

        interact(individual, population, 0)

        self.assertEqual(individual.fitness, expected_fitness)

    def test_cooperator_against_cooperator(self):
        self.check_fitness("cooperate", "cooperate", 2)

    def test_cooperator_against_defector(self):
        self.check_fitness("cooperate", "defect", 0)

    def test_defector_against_cooperator(self):
        self.check_fitness("defect", "cooperate", 3)

    def test_defector_against_defector(self):
        self.check_fitness("defect", "defect", 1)

if __name__ == "__main__":
    unittest.main()
