import random
import statistics

from exercise_1 import (
    POPULATION_SIZE, NUMBER_OF_GENERATIONS, NUMBER_OF_REPLICATIONS, RANDOM_SEED,
    create_population, simulate_generation, calculate_cooperator_frequency,
)


def run_replicates(assortment, seed):
    """Run the replicate simulations for one assortment value."""
    random.seed(seed)
    final_cooperator_frequencies = []
    for replication in range(NUMBER_OF_REPLICATIONS):
        population = create_population(POPULATION_SIZE)
        for generation in range(NUMBER_OF_GENERATIONS):
            population = simulate_generation(population, assortment)
        final_frequency = calculate_cooperator_frequency(population)
        final_cooperator_frequencies.append(final_frequency)
    return final_cooperator_frequencies


def run_sweep(assortment_values, seed=RANDOM_SEED):
    seeds = [seed + i for i in range(len(assortment_values))]
    replicate_frequencies = [run_replicates(assortment, seeds[i])
                             for i, assortment in enumerate(assortment_values)]
    average_cooperator_frequencies = [statistics.mean(frequencies)
                                     for frequencies in replicate_frequencies]
    return average_cooperator_frequencies, replicate_frequencies
