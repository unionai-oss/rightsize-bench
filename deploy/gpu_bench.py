"""Deploy unit for RightSizeGPU Bench stations.

    CFG=.flyte/config.yaml
    uv run flyte --config $CFG deploy deploy/gpu_bench.py gpubench_env

    # shake out generate -> measure on one task per family
    uv run flyte --config $CFG run deploy/gpu_bench.py gpu_pilot

The factory that wires these into the benchmark is `deploy/gpu_bench_factory.py`.
"""

from resource_tuner.bench.gpu_stations import train_llm_arm  # noqa: F401
from resource_tuner.bench_gpu.envs import gpubench_env  # noqa: F401
from resource_tuner.bench_gpu.stations import (  # noqa: F401
    gpu_leaderboard,
    gpu_peek,
    gpu_pilot,
    fit_gpu_arm,
    pool_gpu_arms,
    generate_gpu_runs,
    measure_gpu_bench,
    score_gpu_arm,
)
