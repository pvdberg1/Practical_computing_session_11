SESSION 11 - Instructor briefing

The practical starts with the completed final optional extra of Session 8: the
cooperation model with assortative interaction. The student version is still
recognisable as that single script, with a deliberate fitness calculation bug,
two initial assortment values, and a short parameter-file reader.

Distribute only the student files directly in Practical_updated, including data/.
Keep this instructor package private. The Student subfolder here is a matching
copy for instructor reference. The supplied .gitignore example excludes this
instructor subtree.

Exercise 1: students run the original-style simulation with assortment 0 and 1,
then write a plain assert test for interactions between different strategies.
They correct the fitness calculation, read the parameter file and handle its
single malformed line (0,65) with try/except ValueError.

Exercise 2: students commit the corrected model to a private repository, time
it using exercise_2.py, identify the expensive repeated work with cProfile,
and optimise exercise_1.py. They compare times and mean final frequencies.
Keep the hint and reference implementation back until students need them.

Exercise 3: exercise_3.py introduces the refactored sweep, importing the model
functions from exercise_1.py. Students switch the timing script's run_sweep
import, check the sequential implementation, then use ProcessPoolExecutor.map
with two and four workers. A speedup is not guaranteed due to process overhead.

The completed stage snapshots, illustrative timings and validation results are
in solutions/. More detailed practical guidance is in Session 11/instructor_notes.
The last briefing slide gives optional GenAI discussion points: understand and
validate suggested code changes rather than using them uncritically.
