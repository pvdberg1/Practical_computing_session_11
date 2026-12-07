SESSION 11 PRACTICAL
====================

Open this folder in your IDE and use the Python environment prepared for
Practical Computing. Matplotlib is needed for Exercise 1.

Follow the accompanying exercise document and run the commands from this folder.

Exercise 1:
    Start with exercise_1.py, based on the final optional exercise of Session 8.
    Use test_simulation.py to write and run the unit test.
    python exercise_1.py
    python test_simulation.py

Exercise 2:
    Use exercise_2.py to time and profile your corrected simulation.
    Make the improvements in exercise_1.py.
    python exercise_2.py
    python -m cProfile -s cumulative exercise_2.py

Exercise 3:
    Use the new exercise_3.py starter, which imports your improved simulation.
    Adapt this script for multiprocessing as instructed in the exercise document.
    Use exercise_2.py again for timing after changing its imports.
