from time import perf_counter

from exercise_1 import read_assortment_values
from exercise_3 import run_sweep


def main():
    assortment_values = read_assortment_values()

    start_time = perf_counter()
    averages, replicate_frequencies = run_sweep(assortment_values)
    elapsed = perf_counter() - start_time

    print("Mean final cooperator frequencies:", averages)
    print(f"Execution time: {elapsed:.3f} seconds")


if __name__ == "__main__":
    main()
