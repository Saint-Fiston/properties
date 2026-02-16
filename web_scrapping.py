# PROPERTY24 JOHANNESBURG DATA
# ==============================================================================================================

from playwright.sync_api import sync_playwright
import csv


def scrape_property_details(playwright):
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    page.set_default_timeout(60000)
    page.goto("https://www.property24.com/for-sale/johannesburg/gauteng/100", timeout=60000)
    page.wait_for_selector(".p24_regularTile", timeout=60000)

    page_number = 1
    all_properties = []
    max_pages = 50  # Safety limit

    while page_number <= max_pages:
        print(f"Scraping page {page_number}...")

        page.wait_for_selector(".p24_regularTile", timeout=60000)

        tiles = page.locator(".p24_regularTile").all()

        for tile in tiles:
            title = ""
            description = ""
            location = ""
            address = ""
            price = ""
            bedrooms = ""
            bathrooms = ""
            parking = ""
            size = ""

            try:
                if tile.locator(".p24_title").count() > 0:
                    title = tile.locator(".p24_title").first.text_content().strip()
            except:
                pass

            try:
                if tile.locator(".p24_excerpt").count() > 0:
                    description = tile.locator(".p24_excerpt").first.text_content().strip()
            except:
                pass

            try:
                if tile.locator(".p24_location").count() > 0:
                    location = tile.locator(".p24_location").first.text_content().strip()
            except:
                pass

            try:
                if tile.locator(".p24_address").count() > 0:
                    address = tile.locator(".p24_address").first.text_content().strip()
            except:
                pass

            try:
                if tile.locator(".p24_price").count() > 0:
                    price = tile.locator(".p24_price").first.text_content().strip()
            except:
                pass

            # Features - use the title attribute to identify each one
            try:
                bed_el = tile.locator('.p24_featureDetails[title="Bedrooms"]')
                if bed_el.count() > 0:
                    bedrooms = bed_el.locator("span").first.text_content().strip()
            except:
                pass

            try:
                bath_el = tile.locator('.p24_featureDetails[title="Bathrooms"]')
                if bath_el.count() > 0:
                    bathrooms = bath_el.locator("span").first.text_content().strip()
            except:
                pass

            try:
                park_el = tile.locator('.p24_featureDetails[title="Parking Spaces"]')
                if park_el.count() > 0:
                    parking = park_el.locator("span").first.text_content().strip()
            except:
                pass

            try:
                if tile.locator(".p24_size span").count() > 0:
                    size = tile.locator(".p24_size span").first.text_content().strip()
            except:
                pass

            all_properties.append({
                "title": title,
                "description": description,
                "location": location,
                "address": address,
                "price": price,
                "bedrooms": bedrooms,
                "bathrooms": bathrooms,
                "parking": parking,
                "size": size,
            })

        print(f"  Collected {len(all_properties)} properties so far.")

        # Check if there's a next page
        next_button = page.locator("a.pull-right[data-pagenumber]")

        if next_button.count() == 0:
            print("No more pages.")
            break

        # Get the next page URL and navigate directly
        next_url = next_button.get_attribute("href")
        if not next_url:
            print("No next URL found.")
            break

        print(f"  Going to: {next_url}")
        page.goto(next_url, timeout=60000)
        page.wait_for_selector(".p24_regularTile", timeout=60000)

        page_number += 1

    browser.close()

    with open("properties.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["title", "description", "location", "address",
                        "price", "bedrooms", "bathrooms", "parking", "size"],
        )
        writer.writeheader()
        writer.writerows(all_properties)

    print(f"\nDone! Scraped {len(all_properties)} properties to properties.csv")


with sync_playwright() as playwright:
    scrape_property_details(playwright)