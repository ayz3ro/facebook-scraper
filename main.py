import asyncio
import logging
from time import strftime

from scraper.exporter import save_to_csv
from scraper.scraper import scrape_hotels


def get_user_input() -> tuple[str, int, int]:
    """Receiving and validating user input."""
    location = input("Enter the location (e.g., Berlin): ").strip()
    while True:
        try:
            days_amount = int(input("How many next days to parse? "))
            if days_amount <= 0:
                raise ValueError
            break
        except ValueError:
            print("Please enter a valid positive integer for the number of pages.")

    return location, days_amount


def generate_filename(location: str) -> str:
    """Creating a file name with the current date."""
    date_str = strftime('%Y-%m-%d')
    return f"{location}_{date_str}.csv".replace(" ", "_")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

    location, days_amount = get_user_input()
    logging.info(f"Starting scraping: location='{location}', days_amount={days_amount}")
    try:
        result = asyncio.run(scrape_hotels(location, days_amount))

        if not result:
            logging.warning("No hotels found.")
        filename = generate_filename(location)
        save_to_csv(result, filename)
        logging.info(f"Data saved to {filename}")
    except Exception as e:
        logging.exception("An error occurred during scraping or saving.")
