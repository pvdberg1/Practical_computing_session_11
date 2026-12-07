# IMPORTS

import random
import matplotlib.pyplot as plt
import statistics


# GLOBALS

POPULATION_SIZE = 100
NUMBER_OF_GENERATIONS = 100
MUTATION_PROBABILITY = 0.01
ASSORTMENT = 0
RANDOM_SEED = 42
PRINT_INTERVAL = 1  # Print every generation
NUMBER_OF_REPLICATIONS = 10
ASSORTMENT_VALUES = [0, 1]

# Rows describe the focal individual; columns describe its partner.
# The entries already include baseline fitness 1.
PAYOFF_MATRIX = {
    "cooperate": {"cooperate": 2, "defect": 0},
    "defect": {"cooperate": 3, "defect": 1},
}


# CLASSES

class Individual:
    def __init__(self, assigned_strategy):
        if assigned_strategy not in ("cooperate", "defect"):
            raise ValueError("Strategy must be 'cooperate' or 'defect'.")
        self.strategy = assigned_strategy
        self.fitness = 0

    def reproduce(self):
        """Return a new individual with the inherited or mutated strategy."""
        offspring_strategy = self.strategy

        if random.random() < MUTATION_PROBABILITY:
            if offspring_strategy == "cooperate":
                offspring_strategy = "defect"
            else:
                offspring_strategy = "cooperate"

        return Individual(offspring_strategy)


# FUNCTIONS

def create_population(population_size):
    """Return a population of individuals with randomly assigned cooperation strategies."""
    population = []
    for i in range(population_size):
        strategy = random.choice(("cooperate", "defect"))
        population.append(Individual(strategy))

    return population


def calculate_cooperator_frequency(population):
    """Return the fraction of individuals that cooperate."""
    number_of_cooperators = sum(
        individual.strategy == "cooperate" for individual in population
    )
    return number_of_cooperators / len(population)


def make_strategy_groups(population):
    """Group the individuals by strategy."""
    strategy_groups = {"cooperate": [], "defect": []}
    for individual in population:
        strategy_groups[individual.strategy].append(individual)
    return strategy_groups


def choose_partner(population, individual, assortment, strategy_groups=None):
    """Prefer another individual of the focal strategy with probability assortment."""
    if not 0 <= assortment <= 1:
        raise ValueError("Assortment must be between 0 and 1.")

    if strategy_groups is None:
        strategy_groups = make_strategy_groups(population)
    same_strategy_individuals = strategy_groups[individual.strategy]

    if assortment > 0 and len(same_strategy_individuals) > 1:
        if random.random() < assortment:
            possible_partners = same_strategy_individuals.copy()
            possible_partners.remove(individual)
            return random.choice(possible_partners)

    # Fallback when matching is not chosen or no matching other exists.
    possible_partners = population.copy()
    possible_partners.remove(individual)
    return random.choice(possible_partners)


def interact(individual, population, assortment, strategy_groups=None):
    """Assign the focal individual's fitness from one interaction."""
    partner = choose_partner(population, individual, assortment, strategy_groups)
    individual.fitness = PAYOFF_MATRIX[individual.strategy][partner.strategy]


def simulate_generation(population, assortment):
    """Return the offspring after interactions and fitness-weighted sampling."""
    strategy_groups = make_strategy_groups(population)
    for individual in population:
        interact(individual, population, assortment, strategy_groups)

    fitnesses = [individual.fitness for individual in population]
    if any(fitness < 0 for fitness in fitnesses):
        raise ValueError("Fitness values cannot be negative.")
    if sum(fitnesses) == 0:
        raise RuntimeError("Reproduction requires positive total fitness.")

    parents = random.choices(population, weights=fitnesses, k=len(population))
    offspring = [parent.reproduce() for parent in parents]
    return offspring


def read_assortment_values(filename="data/assortment_values.txt"):
    """Read one assortment value per line."""
    assortment_values = []
    with open(filename, "r") as file:
        for line in file:
            try:
                assortment_values.append(float(line.strip()))
            except ValueError:
                print(f"Skipping invalid assortment value: {line.strip()}")
    return assortment_values


def run_sweep(
    assortment_values=ASSORTMENT_VALUES,
    population_size=POPULATION_SIZE,
    number_of_generations=NUMBER_OF_GENERATIONS,
    number_of_replications=NUMBER_OF_REPLICATIONS,
    seed=RANDOM_SEED,
):
    """Return replicate means and all final replicate frequencies."""
    if number_of_generations < 0:
        raise ValueError("Number of generations cannot be negative.")
    if not 0 <= MUTATION_PROBABILITY <= 1:
        raise ValueError("Mutation probability must be between 0 and 1.")
    if number_of_replications < 1:
        raise ValueError("Run at least one replicate per assortment value.")

    average_cooperator_frequencies = []
    replicate_frequencies = []

    for assortment_index, assortment in enumerate(assortment_values):
        random.seed(seed + assortment_index)

        final_cooperator_frequencies = []

        for replication in range(number_of_replications):

            population = create_population(population_size)

            for generation in range(number_of_generations):
                population = simulate_generation(population, assortment)

            final_frequency = calculate_cooperator_frequency(population)
            final_cooperator_frequencies.append(final_frequency)

        replicate_frequencies.append(final_cooperator_frequencies)
        average_cooperator_frequencies.append(
            statistics.mean(final_cooperator_frequencies)
        )

    return average_cooperator_frequencies, replicate_frequencies


# MAIN

def main(
    assortment_values=ASSORTMENT_VALUES,
    population_size=POPULATION_SIZE,
    number_of_generations=NUMBER_OF_GENERATIONS,
    number_of_replications=NUMBER_OF_REPLICATIONS,
    seed=RANDOM_SEED,
):
    """Run the replicates, plot their means and return means and raw results."""
    averages, replicate_frequencies = run_sweep(
        assortment_values,
        population_size,
        number_of_generations,
        number_of_replications,
        seed,
    )

    plt.figure()
    plt.plot(assortment_values, averages, marker="o")
    plt.xlabel("Assortment")
    plt.ylabel("Mean final cooperator frequency")
    plt.ylim(0, 1)
    plt.show()


if __name__ == "__main__":
    main(
        read_assortment_values(),
        POPULATION_SIZE,
        NUMBER_OF_GENERATIONS,
        NUMBER_OF_REPLICATIONS,
        RANDOM_SEED,
    )
