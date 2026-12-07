SESSION 11 - INSTRUCTOR SOLUTIONS
=================================

Each folder is a runnable snapshot after its indicated exercise. Run commands
from that folder. Keep these solutions private. The student materials are the
files directly in Session 11/Practical_updated, plus the data folder; do not
distribute the nested instructor package.

Exercise 1 - testing and handling errors
----------------------------------------

Start from the final optional extra of Session 8 (exercise_2_solution_optional_extra.py).
The new exercise_1.py keeps that code structure, with only the changes needed for
the tests and the parameter file. Initially ASSORTMENT_VALUES = [0, 1], so students
can compare low and high assortment without waiting for a full sweep.

The planted bug reverses the row (focal individual) and column (partner) in the
payoff matrix lookup in interact(). In a population of one cooperator and one
defector, each must interact with the other. Correct fitness values are 0 for the
cooperator and 3 for the defector. The student's test uses plain assert statements.
After the fix, low assortment should lead to overwhelmingly defecting populations,
and high assortment should lead to overwhelmingly cooperating populations.

The parameter file includes one malformed line (0,65). The solution catches
ValueError while converting that line to float, prints a warning and continues
with all 11 valid values. Students change the first argument of the main() call
to read_assortment_values() at the bottom of exercise_1.py.

From exercise_1:
    python test_simulation.py
    python exercise_1.py

For repeatable profiling, random.seed(seed + assortment_index) starts each
assortment value's sequence of 10 replicates. The original Session 8 code
accepted a seed argument but did not use it. This is the only change in
simulation control; the nested loops and the model are familiar.

Mean final cooperator frequencies with the supplied settings:
    0.0: 0.008
    0.1: 0.006
    0.2: 0.010
    0.3: 0.014
    0.4: 0.037
    0.5: 0.492
    0.6: 0.942
    0.7: 0.938
    0.8: 0.953
    0.9: 0.959
    1.0: 0.965

Exercise 2 - Git, profiling, optimisation
-----------------------------------------

Students should commit and push their corrected, unoptimised code first.
The ignore-file example excludes caches, generated results/profiler output,
and the instructor package in case the complete local folder is present.
Rename it to .gitignore before git add .

From exercise_1 (corrected but not yet optimised):
    python exercise_2.py
    python -m cProfile -s cumulative exercise_2.py

The timing script prints the means and elapsed time; it does not create a
baseline file. Keep these printed means for comparison. Timing should use
the unprofiled script because the profiler itself adds overhead.
In a measured cProfile run, the sweep took 39.96 s, of which 38.02 s
was cumulative time in choose_partner (1,100,000 calls).

Do not explain the bottleneck before students identify it. choose_partner()
builds lists by walking through the whole population for every interaction.
The solution creates strategy groups once per generation, then passes the
groups through interact() to choose_partner(). Copy only the required list
before removing the focal individual. The chosen group's order and number of
random draws must remain unchanged, including the fallback when no matching
partner exists. A helper function is introduced only now. The optional
strategy_groups=None fallback in this solution keeps the original test API.

From exercise_2 (optimised):
    python exercise_2.py
    python test_simulation.py  (optional)

The optional tests also check pairs of cooperating individuals (fitness 2)
and pairs of defecting individuals (fitness 1). All replicate frequencies
from the corrected and optimised models agreed exactly in validation.

Exercise 3 - parallelisation
----------------------------

Students first inspect the new exercise_3.py starter, which imports their
optimised model and refactors the familiar nested loops into
run_replicates(assortment, seed), a function executing all replicates for one
assortment value. The list of seeds is the same as in Exercise 1. No parallel
implementation is supplied in the student starter.

The timing script's imports change from the original single line to:
    from exercise_1 import read_assortment_values
    from exercise_3 import run_sweep

The solution uses ProcessPoolExecutor with pool.map over assortment values
and seeds, preserving the order of the results. The solution's run_sweep
has workers=2 by default. Change the default to 4 and run:
    python exercise_2.py
again, comparing the means and elapsed times with the sequential run.

Example measured execution times (100 individuals, 100 generations, 10
replicates per assortment; 110 simulations):
    Corrected sequential model: 6.90 s
    Optimised sequential model: 1.51 s
    Optimised model, 2 workers: 1.80 s
    Optimised model, 4 workers: 1.40 s

These are illustrative observations on the current machine, not guaranteed
speedups. On Windows, new processes import the simulation (including
Matplotlib) and take time to start. Multiprocessing can therefore be slower
than the optimised sequential run at this workload. All means and every raw
replicate frequency matched exactly between the four runs.

Validation
----------

The corrected mixed-pair test and optional same-strategy tests passed.
The complete 110-simulation sweep produced identical mean and raw results
in all four tested execution modes (one corrected sequential, one optimised
sequential, two parallel worker settings). The malformed parameter line was
correctly reported and skipped. Tested on the practical-computing_ses10
environment on Windows. No GitHub repository was created or modified.
