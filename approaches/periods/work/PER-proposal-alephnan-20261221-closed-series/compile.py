"""Build the exact proof graph with Lean only. Called inside the offline sandbox."""
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from graphlib import TopologicalSorter
from collections import defaultdict
import json
import os
from pathlib import Path
import subprocess as sp
import sys
import time

out = Path("/out")
graph = json.loads(Path("/index/graph.json").read_text())
packages = sorted(Path("/pkgs").glob("*/.lake/build/lib/lean"))
available = {p.relative_to(b).as_posix()[:-6].replace("/", ".")
             for b in packages for p in b.rglob("*.olean")}
expected = {line.split()[0] for line in Path("/index/hashes").read_text().splitlines()}
if available != expected or len(expected) != 4650:
    raise SystemExit("Mathlib object path mismatch")
if list(Path("/pkgs").rglob("*.so")) or list(Path("/pkgs").rglob("*.lean")):
    raise SystemExit("Unexpected shared library or source in Mathlib cache")
if any(out.iterdir()):
    raise SystemExit("Proof build requires an empty output directory")
os.environ["LEAN_PATH"] = os.pathsep.join([str(out)] + [str(p) for p in packages])


def compile_module(name):
    obj = out / (name + ".olean")
    obj.parent.mkdir(parents=True, exist_ok=True)
    root = "/oai/lean" if name.startswith("OAI/") else "/ak"
    cmd = ["lean", "-j2", "-s65536", "-o", obj, name + ".lean"]
    proc = sp.run(cmd, cwd=root, stdout=sp.PIPE, stderr=sp.STDOUT, timeout=480)
    msg = proc.stdout.decode(errors="replace")
    (out / (name + ".log")).write_text(msg)
    if proc.returncode or not obj.is_file() or "sorryAx" in msg or "declaration uses 'sorry'" in msg:
        raise SystemExit(f"Failure in {name}\n{msg[-1800:]}")
    if name == "upstream/WithOpenAI":
        print(msg, flush=True)


def build(jobs):
    priority = defaultdict(int)
    for name in reversed(list(TopologicalSorter(graph).static_order())):
        for dep in graph[name]:
            priority[dep] = max(priority[dep], priority[name] + 1)
    queue = TopologicalSorter(graph)
    queue.prepare()
    pending, running = [], {}
    start, count = time.monotonic(), 0
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        while queue.is_active():
            pending.extend(queue.get_ready())
            pending.sort(key=lambda name: priority[name])
            while len(running) < jobs and pending:
                name = pending.pop()
                running[pool.submit(compile_module, name)] = name
            done, _ = wait(running, return_when=FIRST_COMPLETED)
            for task in done:
                task.result()
                name = running.pop(task)
                queue.done(name)
                count += 1
                print(count, round(time.monotonic() - start, 1), name, flush=True)
    if count != 732:
        raise SystemExit(f"Incomplete build of {count} modules")


if __name__ == "__main__":
    build(int(sys.argv[1]))
