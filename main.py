import sys
import asyncio

if sys.platform == "win32":
    policy = getattr(asyncio, "WindowsProactorEventLoopPolicy", None)
    if policy is not None:
        try:
            asyncio.set_event_loop_policy(policy())
            print(">>> WindowsProactorEventLoopPolicy set (CLI)")
        except Exception as e:
            print(f">>> WARNING: Could not set Proactor policy in CLI: {e}")

from workflows.sample_workflow import run_workflow, get_available_tasks


async def _subprocess_probe():
    try:
        proc = await asyncio.create_subprocess_exec(
            sys.executable, "-c", "print('ok')",
            stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE
        )
        out, err = await proc.communicate()
        if proc.returncode != 0 or b"ok" not in out:
            raise RuntimeError(f"Probe failed rc={proc.returncode} out={out!r} err={err!r}")
        print("✅ asyncio subprocess probe passed (CLI).")
    except NotImplementedError as e:
        raise SystemExit(
            "This Python/loop cannot spawn subprocesses on Windows.\n"
            "Use Python 3.12.x, or run with a Proactor event loop."
        ) from e

if __name__ == "__main__":
    tasks = get_available_tasks()["tasks"] or ["auth1"]
    async def _run():
        await _subprocess_probe()
        await run_workflow([tasks[0]])
    asyncio.run(_run())