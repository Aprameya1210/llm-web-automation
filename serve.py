import sys
import asyncio
import uvicorn

if sys.platform == "win32":
    policy = getattr(asyncio, "WindowsProactorEventLoopPolicy", None)
    if policy is not None:
        asyncio.set_event_loop_policy(policy())
        print(">>> Proactor loop set (server runner)")

def run():
    uvicorn.run(
        "main_service:app",
        host="127.0.0.1",
        port=8000,
        reload=False,
        loop="asyncio",
        http="h11"
    )

if __name__ == "__main__":
    run()