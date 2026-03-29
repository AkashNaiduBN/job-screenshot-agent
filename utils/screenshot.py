from playwright.sync_api import sync_playwright
import os
import re
from datetime import datetime

def get_filename(url):
    safe_url = re.sub(r'[^a-zA-Z0-9]', '_', url)[:50]
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"screenshots/{safe_url}_{timestamp}.png"

def capture_screenshots(urls):
    screenshots = []
    failures = []

    os.makedirs("screenshots", exist_ok=True)

    with sync_playwright() as p:

        print("Running headless browser for normal URLs...")
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        for i, url in enumerate(urls):
            try:
                print(f"\nOpening ({i+1}/{len(urls)}): {url}")

                page.goto(url, timeout=30000)
                page.wait_for_load_state("load")
                page.wait_for_timeout(3000)

                path = get_filename(url)
                page.screenshot(path=path, full_page=True)

                print(f"Saved: {path}")
                screenshots.append(path)

            except Exception as e:
                print(f"Headless failed: {url} -> {e}")

                # 🔥 RETRY FOR LINKEDIN / BLOCKED SITES
                try:
                    print("Retrying with persistent browser (for LinkedIn)...")

                    browser2 = p.chromium.launch_persistent_context(
                        user_data_dir="./chrome-profile",
                        headless=False
                    )

                    page2 = browser2.new_page()

                    page2.goto(url, timeout=60000)
                    page2.wait_for_load_state("load")
                    page2.wait_for_timeout(5000)

                    path = get_filename(url)
                    page2.screenshot(path=path, full_page=True)

                    print(f"Saved (retry): {path}")
                    screenshots.append(path)

                    browser2.close()

                except Exception as e2:
                    print(f"Retry failed: {url} -> {e2}")
                    failures.append((url, str(e2)))

        browser.close()

    return screenshots, failures