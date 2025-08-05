import logging
from datetime import datetime, timedelta
from random import randint

from playwright.async_api import async_playwright

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")


async def scrape_hotels(hotel_location: str, days_amount: int, ) -> list:
    data = []
    today = datetime.today()

    logging.info(f"Starting hotel scraping for location: {hotel_location}, days: {days_amount}")

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115 Safari/537.36")

        page = await context.new_page()

        for day_offset in range(days_amount):
            checkin = today + timedelta(days=day_offset)
            checkout = checkin + timedelta(days=1)
            checkin_str = checkin.strftime('%Y-%m-%d')
            checkout_str = checkout.strftime('%Y-%m-%d')

            search_url = f"https://www.booking.com/searchresults.html?ss={hotel_location.replace(' ', '+')}&checkin_year_month_monthday={checkin_str}&checkout_year_month_monthday={checkout_str}&group_adults=2&no_rooms=1"
            logging.info(f"Navigating to {search_url}")

            await page.goto(search_url)
            wait_time = randint(5000, 7000)
            await page.wait_for_timeout(wait_time)
            logging.info(f"Waiting for {wait_time}ms and scraping results for check-in date: {checkin_str}")

            hotel_cards = await page.query_selector_all('div[data-testid="property-card"]')
            logging.info(f"Found {len(hotel_cards)} hotel cards")

            for hotel in hotel_cards[:50]:
                try:
                    name_elem = await hotel.query_selector('div[data-testid="title"]')
                    name = await name_elem.text_content() if name_elem else None

                    address_elem = await hotel.query_selector('span[data-testid="address"]')
                    address = await address_elem.text_content() if address_elem else None


                    price_elem = await hotel.query_selector('span[data-testid="price-and-discounted-price"]')
                    if not price_elem:
                        price_elem = await hotel.query_selector('span[data-testid="price"]')  # Fallback
                    price = await price_elem.text_content() if price_elem else None

                    url_elem = await hotel.query_selector('a[data-testid="title-link"]')
                    hotel_url = await url_elem.get_attribute('href') if url_elem else None
                    full_url = f"{hotel_url.split('?')[0]}" if hotel_url else None

                    cancellation_policy = "Check booking page"

                    data.append(
                        {"Hotel name": name.strip() if name else None, "Address": address.strip() if address else None,
                         "Price per night": price.strip() if price else None,
                         "Cancellation policy": cancellation_policy, "Booking.com URL": full_url,
                         "Date of stay": checkin_str})

                    logging.info(f"Added hotel: {name.strip() if name else 'Unnamed hotel'}")

                except Exception as e:
                    logging.error(f"Error extracting a hotel on {checkin_str}: {e}", exc_info=True)
                    continue

        await browser.close()
        logging.info("Finished scraping and closed the browser.")

    return data
