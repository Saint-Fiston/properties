from playwright.sync_api import sync_playwright


def debug_tile(playwright):
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    page.set_default_timeout(60000)
    page.goto("https://www.property24.com/for-sale/johannesburg/gauteng/100", timeout=60000)
    page.wait_for_selector(".p24_regularTile", timeout=60000)

    tiles = page.locator(".p24_regularTile").all()
    print(f"Found {len(tiles)} tiles\n")

    # Inspect first 2 tiles
    for i, tile in enumerate(tiles[:2]):
        print(f"=== TILE {i+1} FULL HTML ===")
        html = tile.inner_html()
        print(html[:5000])
        print("\n")

        # Try to get basic info
        print(f"--- TILE {i+1} TEXT CONTENT ---")

        selectors_to_try = [
            ".p24_title",
            ".p24_excerpt", 
            ".p24_location",
            ".p24_address",
            ".p24_price",
            ".p24_size",
            ".p24_featureDetails",
            ".p24_masonryTileDetail",
            ".p24_propertyFeatures",
            ".p24_listingCard",
            "[class*='feature']",
            "[class*='bed']",
            "[class*='bath']",
            "[class*='garage']",
            "[class*='parking']",
            "span.p24_featureAmount",
        ]

        for sel in selectors_to_try:
            count = tile.locator(sel).count()
            if count > 0:
                texts = tile.locator(sel).all_text_contents()
                print(f"  {sel}: {count} found -> {[t.strip()[:80] for t in texts]}")
            else:
                print(f"  {sel}: 0 found")

        print("\n")

    input("Press Enter to close...")
    browser.close()


with sync_playwright() as playwright:
    debug_tile(playwright)