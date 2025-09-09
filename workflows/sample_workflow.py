import asyncio
import os
import time
import uuid
from fastapi import HTTPException
from dotenv import dotenv_values, load_dotenv
from utils.task_runner import run_task
from tasks.definitions import get_task_templates
from browser_use import ChatGoogle

load_dotenv()

def _get_google_api_key() -> str:
    key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    if not key:
        raise HTTPException(
            status_code=500,
            detail=(
                "Missing GOOGLE_API_KEY (or GEMINI_API_KEY) in environment.\n"
                "Set it in your shell or .env file."
            ),
        )
    return key

def get_llm():
    _get_google_api_key()
    return ChatGoogle(model="gemini-2.5-flash")

async def run_workflow(flow_sequence):
    env_vars = dotenv_values(".env")
    task_templates = get_task_templates(env_vars)

    invalid = [t for t in flow_sequence if t not in task_templates]
    if invalid:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid tasks: {', '.join(invalid)}. Valid: {', '.join(task_templates)}",
        )

    llm = get_llm()
    workflow_id = str(uuid.uuid4())
    print(f"Starting workflow {workflow_id} with tasks: {flow_sequence}")

    results = {}

    for task_name in flow_sequence:
        task_content = task_templates[task_name]
        combined_task = f"""
# ======================================================
# TASK: {task_name.upper()}
# ======================================================
{task_content}

# ======================================================
# END OF TASK
# ======================================================
"""
        started = time.time()
        task_log_dir = f"logs/{task_name}_{workflow_id}"

        try:
            task_result = await asyncio.wait_for(
                run_task(combined_task, llm, save_path=task_log_dir, browser=None),
                timeout=900,
            )
            status = "completed"
            result_text = task_result
        except asyncio.TimeoutError:
            status = "timeout"
            result_text = "Task timed out after 15 minutes"
        except Exception as e:
            status = "error"
            result_text = str(e)

        results[task_name] = {"status": status, "result": result_text}
        elapsed = time.time() - started
        print(f"Completed task {task_name} in {elapsed:.2f}s with status {status}")

    print(f"Workflow {workflow_id} completed")
    return results

def get_available_tasks():
    env_vars = dotenv_values(".env")
    task_templates = get_task_templates(env_vars)
    return {"tasks": list(task_templates.keys())}