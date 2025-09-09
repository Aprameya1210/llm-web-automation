import sys
import asyncio
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from workflows.sample_workflow import run_workflow, get_available_tasks

if sys.platform == "win32":
    try:
        asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
        print(">>> WindowsProactorEventLoopPolicy set (subprocess support for Playwright)!")
    except Exception as e:
        print(f">>> Failed to set Proactor policy: {e}")
else:
    print(">>> Non-Windows platform")

import sys, asyncio

async def _subprocess_probe():
    try:
        proc = await asyncio.create_subprocess_exec(
            sys.executable, "-c", "print('ok')",
            stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE
        )
        out, err = await proc.communicate()
        assert proc.returncode == 0 and b"ok" in out
        print("✅ asyncio subprocess probe passed (API).")
    except NotImplementedError as e:
        # Clear message that points to the fix
        raise RuntimeError(
            "This process is using a Windows event loop that cannot spawn subprocesses. "
            "Run the server via `python serve.py` (no --reload) so Proactor is set before Uvicorn starts."
        ) from e

app = FastAPI()

@app.on_event("startup")
async def _startup_probe():
    await _subprocess_probe()

app = FastAPI()

class BatchWorkflowRequest(BaseModel):
    batch_flows: List[List[str]]

@app.post("/run_workflow_batch")
async def run_workflow_batch(req: BatchWorkflowRequest):
    results = []
    BATCH_SIZE = 5
    try:
        for i in range(0, len(req.batch_flows), BATCH_SIZE):
            current_batch = req.batch_flows[i:i + BATCH_SIZE]
            coros = [run_workflow(flows) for flows in current_batch]
            batch_results = await asyncio.gather(*coros, return_exceptions=True)

            for r in batch_results:
                if isinstance(r, Exception):
                    results.append({"__workflow__": {"status": "error", "result": str(r)}})
                else:
                    results.append(r)

        return {"status": "completed", "results": results}
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/get_available_tasks")
def get_all_workflows():
    try:
        return {"status": "completed", "result": get_available_tasks()}
    except Exception as ex:
        raise HTTPException(status_code=500, detail=str(ex))

@app.get("/health")
async def health():
    return {"ok": True}