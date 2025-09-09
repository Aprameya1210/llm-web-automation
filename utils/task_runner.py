import os
import asyncio

if os.getenv("INSPECTOR", "false").lower() == "true":
    os.environ.setdefault("PWDEBUG", "1")

try:
    from browser_use import Browser as _PublicBrowser, BrowserProfile
    _Browser = _PublicBrowser
except Exception:
    try:
        from browser_use.browser import BrowserSession as _Browser
        from browser_use import BrowserProfile
    except Exception as e:
        raise ImportError(
            "Could not import a Browser class from browser_use. "
            "Install/upgrade browser-use (e.g., 0.7.x) or adjust import paths."
        ) from e

from browser_use import Agent
from utils.run_artifacts import save_failure_screenshot, build_run_gif

def create_browser(headless: bool | None = None):
    if headless is None:
        headless = False

    profile = BrowserProfile()

    try:
        return _Browser(headless=headless, browser_profile=profile)
    except TypeError:
        return _Browser(profile, headless=headless)

async def run_task(task: str, llm, save_path: str = "logs/run", browser=None):
    browser_created_here = browser is None
    if browser is None:
        browser = create_browser()

    result = None
    gif_path = None
    try:
        try:
            agent = Agent(
                task=task,
                llm=llm,
                browser=browser,
                save_conversation_path=save_path,
                use_vision=True,
                generate_gif=True,
            )
        except TypeError:
            agent = Agent(
                task=task,
                llm=llm,
                browser=browser,
                save_conversation_path=save_path,
                use_vision=True,
            )

        history = await agent.run()

        if hasattr(history, "save_to_file"):
            history.save_to_file(save_path)

        gif_path = build_run_gif(save_path)

        result = history.final_result() if hasattr(history, "final_result") else str(history)

    except Exception as e:
        shot = None
        try:
            shot = save_failure_screenshot(save_path, browser=browser)
        except Exception:
            pass
        result = f"Error: {e}" + (f" | failure_screenshot: {shot}" if shot else "")

    finally:
        if browser_created_here and browser:
            try:
                close = getattr(browser, "close", None)
                if asyncio.iscoroutinefunction(close):
                    await close()
                elif callable(close):
                    close()
            except Exception as close_error:
                print(f"Error closing browser: {close_error}")

    if gif_path:
        result = f"{result}\n[Run GIF: {gif_path}]"

    return result