import asyncio
import os
from tasks.definitions import get_task_templates
from utils.task_runner import run_task
from workflows.sample_workflow import get_llm
from browser_use import Browser, BrowserSession

BATCH_SIZE = 5  # Number of browsers/tasks to run in parallel

async def run_single_task(task_name, task_prompt, llm):
    config = BrowserSession(headless=False)
    browser = Browser(config=config)
    try:
        print(f"Starting agent for task: {task_name}")
        result = await run_task(task_prompt, llm, save_path=f"logs/agent_{task_name}", browser=browser)
        print(f"\nAgent Result for {task_name}:")
        print(result)
        return (task_name, result)
    finally:
        await browser.close()

async def batch_process_tasks(task_items, llm, batch_size):
    results = []
    for i in range(0, len(task_items), batch_size):
        current_batch = task_items[i:i+batch_size]
        coros = [run_single_task(task_name, task_prompt, llm) for task_name, task_prompt in current_batch]
        batch_results = await asyncio.gather(*coros)
        results.extend(batch_results)
    return results

async def main():
    env_vars = {
        "LOGIN_USERNAME": os.environ.get("LOGIN_USERNAME", "standard_user"),
        "LOGIN_PASSWORD": os.environ.get("LOGIN_PASSWORD", "secret_sauce")
    }
    task_templates = get_task_templates(env_vars)
    llm = get_llm()

    task_items = list(task_templates.items())
    results = await batch_process_tasks(task_items, llm, BATCH_SIZE)

    print("\n=== All Batch Results ===")
    for task_name, result in results:
        print(f"Task: {task_name}\nResult: {result}\n")

if __name__ == "__main__":
    asyncio.run(main())