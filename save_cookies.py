#!/usr/bin/env python3
"""
Helper script to save cookies after manually logging into a website.
Use this to capture your authenticated session for reuse.
"""

import asyncio
import json
from playwright.async_api import async_playwright


async def manual_login_and_save_cookies(url: str, output_file: str = "cookies.json"):
    """ 
    Opens a browser window, lets you log in manually, then saves the cookies.
    
    Args:
        url: The website URL to visit
        output_file: Where to save the cookies
    """
    async with async_playwright() as p:
        # Launch browser in non-headless mode
        browser = await p.chromium.launch(
            headless=False,
            args=['--disable-blink-features=AutomationControlled']
        )
        
        context = await browser.new_context(
            user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        )
        
        page = await context.new_page()
        
        # Ensure URL has protocol
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
            
        print(f"[*] Opening {url}")
        print("[*] Please log in manually in the browser window")
        print("[*] Press Enter in this terminal when you're logged in...")
        
        await page.goto(url)
        
        # Wait for user to log in manually
        input("\nPress Enter after logging in successfully...")
        
        # Save cookies
        cookies = await context.cookies()
        with open(output_file, 'w') as f:
            json.dump(cookies, f, indent=2)
            
        print(f"\n[+] Saved {len(cookies)} cookies to {output_file}")
        print("[+] You can now use these cookies with the automation script")
        
        # Show some cookie info
        print("\nCookie domains found:")
        domains = set(cookie.get('domain', '') for cookie in cookies)
        for domain in sorted(domains):
            if domain:
                print(f"   - {domain}")
        
        await browser.close()


if __name__ == "__main__":
    url = input("Enter the website URL: ").strip()
    
    print("\n[*] Starting browser for manual login...")
    asyncio.run(manual_login_and_save_cookies(url))