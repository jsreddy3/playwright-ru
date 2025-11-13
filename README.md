Playwright Cookie Saver

- Save cookies from a manual login flow using Playwright and Chromium.

Getting Started
- Clone and enter the repo: `git clone <repo-url> && cd playwright-ru`
- Create venv: `python3 -m venv .venv && source .venv/bin/activate`

Install + Run
- Install requirements: `pip install -r requirements.txt`
- Install browsers: `python -m playwright install`
- Run the script: `python save_cookies.py`
  - Enter the target URL when prompted
  - Log in in the opened browser
  - Return to terminal and press Enter to save `cookies.json`
