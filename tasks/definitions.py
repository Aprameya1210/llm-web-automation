from dotenv import dotenv_values
from typing import Mapping

def get_task_templates(env_vars: Mapping[str, str]):
    username = env_vars["LOGIN_USERNAME"]
    password = env_vars["LOGIN_PASSWORD"]

    login_block = f"""
        Visit https://www.saucedemo.com.
        Log in with:
        - Username: {username}
        - Password: {password}
        Fill the login form and submit. Wait for the inventory page to load.

        After login, dismiss any cookie banners, modals, or popups:
        - If a visible “Close”, “×”, or “Got it/Accept” button appears, click it.
        - Press ESC up to two times if a modal is focused.
        - Ensure the main inventory grid is fully visible before proceeding.
    """

    task_prompt1 = f"""{login_block}
        Pick a random item and add it to the cart.
        Pick another random item and add it to the cart.
        Locate the cart icon / Go To Cart button and click it.
        Wait for the cart page to load and stop.
    """

    task_prompt2 = f"""{login_block}
        Pick a random item and add it to the cart.
        Locate the cart icon / Go To Cart button and click it.
        Wait for the cart page to load and stop.
    """

    google_test = """
        Visit https://www.google.com.
        In the search box, type "OpenAI GPT-5".
        Press Enter and wait for results to load.
        Click on the first non-sponsored result.
        Wait for the page to fully load.
        Stop when the article is visible.
    """

    youtube_test = """
        Visit https://www.youtube.com.
        In the search bar, type "fastapi tutorial".
        Press Enter and wait for results.
        Click the first video in the list.
        Wait until the video page loads and the player is visible.
    """
    
    idts_test = """
        Go to amazon india and find bajaj almond hair oil and add it to cart.
        If any irrelevant popup appears then close it and move on.
        After adding it to cart, go to cart and verify it is there.
    """
    
    nike_login = """
        Go to nike india and login with
        email - aprameya@yopmail.com
        password - Aprameya-1210
        If OTP is asked then open yopmail in new tab and enter the email in the site
        Fetch the OTP and login
        Else
        Type the nike reactx rejuven8 slide and press enter
        If it is available in size 10 then add it to cart
    """

    return {
        "auth1": task_prompt1,
        "auth2": task_prompt2,
        "google_search": google_test,
        "youtube_tutorial": youtube_test,
        "temp_test": idts_test,
        "nike_test": nike_login,
    }
