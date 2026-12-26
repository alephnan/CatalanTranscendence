"""Common Lean invocation and import ordering for the offline dependency builds."""

from collections import defaultdict
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from graphlib import TopologicalSorter
from heapq import heappop, heappush
import subprocess


def compile_file(root, name, obj, *, options=(), env=None, timeout=None, log=None):
    """Compile one source path (without extension). Treat placeholder proofs as errors."""
    obj.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["lean", "-j2", "-s65536", *options, "-o", obj, name + ".lean"]
    proc = subprocess.run(cmd, cwd=root, env=env, timeout=timeout,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    msg = proc.stdout.decode(errors="replace")
    if log is not None:
        log.write_text(msg)
    # With pp.sorrySource, Lean includes a location inside the quoted expression.
    placeholder = "sorryAx" in msg or ("declaration uses" in msg and "sorry" in msg)
    if proc.returncode or obj.is_symlink() or not obj.is_file() or placeholder:
        raise SystemExit(f"Failure in {name}\n{msg[-3000:]}")
    return msg


def build_modules(graph, jobs, compile_one):
    """Yield each finished module and its result before releasing any dependents."""
    # Prioritize the longest remaining chain of imports.
    depth = defaultdict(int)
    for name in reversed(list(TopologicalSorter(graph).static_order())):
        for dep in graph[name]:
            depth[dep] = max(depth[dep], depth[name] + 1)
    order = TopologicalSorter(graph)
    order.prepare()
    ready, running = [], {}
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        while order.is_active():
            for name in order.get_ready():
                heappush(ready, (-depth[name], name))
            while ready and len(running) < jobs:
                _, name = heappop(ready)
                running[pool.submit(compile_one, name)] = name
            done, _ = wait(running, return_when=FIRST_COMPLETED)
            for task in done:
                name = running.pop(task)
                yield name, task.result()
                order.done(name)
