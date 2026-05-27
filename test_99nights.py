import os
import sys
from playwright.sync_api import sync_playwright

def test_game():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        filepath = "file://" + os.path.abspath("99nights.html")
        page.goto(filepath)

        # Verify title
        assert "99 Nights in the Forest" in page.title(), f"Expected '99 Nights in the Forest' in title, got {page.title()}"

        # Verify Start screen elements
        start_btn = page.locator("#start-btn")
        assert start_btn.is_visible(), "Start button is not visible"

        # Click start
        start_btn.click()

        # Wait a moment for transition
        page.wait_for_timeout(500)

        # Verify game HUD elements are now visible
        night_counter = page.locator("#night-counter")
        assert night_counter.is_visible(), "Night counter HUD is not visible after starting"

        map_canvas = page.locator("#map-canvas")
        assert map_canvas.is_visible(), "Map canvas is not visible after starting"

        print("✅ 99 Nights tests passed successfully!")
        browser.close()

if __name__ == "__main__":
    try:
        test_game()
    except AssertionError as e:
        print(f"❌ Test Failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Unexpected Error: {e}")
        sys.exit(1)
