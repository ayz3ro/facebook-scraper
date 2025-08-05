# 🏨 Hotel Scraper with Playwright

This project is an automated hotel data scraper built using Python and Playwright. It scrapes hotel information from [Booking.com](https://www.booking.com) based on a given location and number of future days.

## 📦 Features

- Scrapes hotel name, address, price per night, and basic cancellation policy.
- Supports multiple days of search.
- Random wait time between requests to avoid bot detection.
- Saves scraped data to CSV format.
- Logs scraping activity for better traceability.

## 🚀 Requirements

- Python 3.8+
- Playwright (with Chromium)
- Pandas

Install all dependencies using:

```bash
pip install -r requirements.txt
```

Then install Playwright's browser binaries:

```bash
playwright install
```

## 🛠️ Usage

Run the scraper with:

```bash
python main.py
```

You will be prompted to:

- Enter a location (e.g., `Berlin`)
- Enter how many future days to scrape (e.g., `3`)

The script will scrape data and save the results in the `data/` folder with a filename like `Berlin_2025-08-05.csv`.

## 📁 Project Structure

```
hotel-scraper/
│
├── scraper/
│   ├── scraper.py          # Core scraping logic
│   └── exporter.py         # CSV export function
│
├── data/                   # Output folder for saved CSV files
│
├── main.py                 # Entry point script
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
└── LICENSE                 # MIT License
```

## 📝 Output Format

The exported CSV includes the following columns:

- `Hotel name`
- `Address`
- `Price per night`
- `Cancellation policy`
- `Booking.com URL`
- `Date of stay`

## 🧪 Example

```
Enter the location (e.g., Berlin): Berlin
How many next days to parse? 2
```

Outputs a file: `data/Berlin_2025-08-05.csv`

## 📄 License

This project is licensed under the [MIT License](LICENSE).
