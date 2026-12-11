"""Suite-wide test settings.

One OpenMP thread per process. The tree arms fit scikit-learn
HistGradientBoosting on toy corpora of a few dozen rows, where a thread per
core is pure overhead, and under pytest-xdist every worker oversubscribes the
machine: the suite went from 30 min to 2 min with this set. It has to be set
before scikit-learn (and its OpenMP runtime) is first imported, which is why
it lives at the top of conftest. An explicit OMP_NUM_THREADS still wins.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
