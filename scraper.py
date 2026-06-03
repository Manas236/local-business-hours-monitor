import requests
from bs4 import BeautifulSoup
import csv
from urllib.parse import urljoin
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class BusinessScraper:
    """
    A scraper to extract operating hours from local business websites.
    """

    def __init__(self, business_list_path="businesses.csv", output_csv_path="business_hours.csv"):
        """
        Initializes the BusinessScraper.

        Args:
            business_list_path (str): Path to the CSV file containing the list of businesses.
                                      Each row should have at least 'name' and 'url'.
            output_csv_path (str): Path to the CSV file where scraped data will be saved.
        """
        self.business_list_path = business_list_path
        self.output_csv_path = output_csv_path
        self.businesses = self._load_businesses()

    def _load_businesses(self):
        """
        Loads the list of businesses from a CSV file.

        Returns:
            list: A list of dictionaries, where each dictionary represents a business
                  with at least 'name' and 'url' keys.
        """
        businesses = []
        try:
            with open(self.business_list_path, mode='r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                if 'name' not in reader.fieldnames or 'url' not in reader.fieldnames:
                    logging.error(f"'{self.business_list_path}' must contain 'name' and 'url' columns.")
                    return []
                for row in reader:
                    if row.get('name') and row.get('url'):
                        businesses.append(row)
                    else:
                        logging.warning(f"Skipping row with missing name or url: {row}")
            logging.info(f"Loaded {len(businesses)} businesses from '{self.business_list_path}'.")
        except FileNotFoundError:
            logging.error(f"Business list file not found at '{self.business_list_path}'. Please create it.")
        except Exception as e:
            logging.error(f"Error loading businesses from '{self.business_list_path}': {e}")
        return businesses

    def _fetch_html(self, url):
        """
        Fetches the HTML content of a given URL.

        Args:
            url (str): The URL to fetch.

        Returns:
            str or None: The HTML content of the page, or None if an error occurred.
        """
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()  # Raise an exception for bad status codes
            return response.text
        except requests.exceptions.RequestException as e:
            logging.error(f"Error fetching URL '{url}': {e}")
            return None

    def _extract_hours(self, html, url):
        """
        Extracts operating hours information from the HTML content.
        This is a generic approach and might need customization for specific websites.

        Args:
            html (str): The HTML content of the page.
            url (str): The URL of the page (used for context in logging).

        Returns:
            dict: A dictionary containing extracted hours information.
                  Keys might include 'opening_hours', 'closing_hours', 'special_hours', 'notes'.
                  Returns an empty dictionary if no relevant information is found.
        """
        if not html:
            return {}

        soup = BeautifulSoup(html, 'html.parser')
        extracted_data = {}

        # --- Common patterns to look for ---
        # This section tries to find common HTML elements that might contain hours.
        # It's highly recommended to inspect the HTML of target websites and refine these selectors.

        # Try to find elements with text that looks like hours (e.g., "Mon-Fri 9am-5pm")
        # This is a very broad search and might pick up irrelevant text.
        potential_hours_elements = soup.find_all(string=lambda text: text and (
            (':' in text and ('am' in text or 'pm' in text or 'open' in text or 'closed' in text or 'today' in text)) or
            ('-' in text and ('am' in text or 'pm' in text or 'open' in text or 'closed' in text))
        ))

        hours_strings = []
        for element_text in potential_hours_elements:
            # Further filtering to try and isolate actual hours
            cleaned_text = element_text.strip()
            if len(cleaned_text) > 10 and any(char.isdigit() for char in cleaned_text): # Basic sanity check
                hours_strings.append(cleaned_text)

        if hours_strings:
            extracted_data['raw_hours_text'] = ", ".join(hours_strings)
            # More sophisticated parsing could be done here to split into opening/closing times etc.
            # For now, we'll keep it as raw text.
            logging.info(f"Found potential hours text on {url}: {', '.join(hours_strings)}")
        else:
            logging.warning(f"No obvious hours text found on {url} using broad search.")

        # --- More specific element targeting (example) ---
        # You can add more specific searches here based on common HTML structures.
        # For example, looking for elements with specific classes or IDs often used for hours.

        # Example: Look for a div with class 'hours-info'
        hours_div = soup.find('div', class_='hours-info')
        if hours_div:
            extracted_data['specific_hours_section'] = hours_div.get_text(separator='\n', strip=True)
            logging.info(f"Found specific 'hours-info' div on {url}.")

        # Example: Look for a table containing hours
        hours_table = soup.find('table')
        if hours_table:
            # This would require parsing table rows and cells
            table_data = []
            for row in hours_table.find_all('tr'):
                cells = [cell.get_text(strip=True) for cell in row.find_all(['td', 'th'])]
                if cells:
                    table_data.append(cells)
            if table_data:
                extracted_data['hours_table_data'] = table_data
                logging.info(f"Found hours table on {url}.")

        # --- Holiday/Special Hours ---
        # This is often harder to find and requires specific keywords.
        special_hours_keywords = ['holiday hours', 'special hours', 'christmas hours', 'new year', 'closed for', 'open late']
        for keyword in special_hours_keywords:
            if keyword in html.lower():
                # Find the surrounding text or element for more context
                # This is a placeholder, actual implementation needs more robust search
                logging.info(f"Potential special hours keyword '{keyword}' found on {url}.")
                extracted_data['potential_special_hours'] = f"Keywords like '{keyword}' were found."
                break # Found one, no need to check other keywords for now

        return extracted_data

    def scrape(self):
        """
        Scrapes the operating hours for all businesses in the loaded list.
        """
        scraped_data = []
        header = ['business_name', 'url', 'scraped_at']

        # Determine headers from potential extraction keys
        potential_keys = set()
        for business in self.businesses:
            url = business['url']
            logging.info(f"Scraping: {business['name']} ({url})")
            html = self._fetch_html(url)
            if html:
                hours_info = self._extract_hours(html, url)
                row_data = {
                    'business_name': business['name'],
                    'url': url,
                    'scraped_at': datetime.datetime.now().isoformat()
                }
                row_data.update(hours_info)
                scraped_data.append(row_data)
                potential_keys.update(hours_info.keys())
            else:
                logging.warning(f"Skipping {business['name']} due to fetch error.")

        if scraped_data:
            # Update header with any dynamically found keys
            header.extend(sorted(list(potential_keys)))
            self._save_to_csv(scraped_data, header)
            logging.info(f"Scraping complete. Saved {len(scraped_data)} records to '{self.output_csv_path}'.")
        else:
            logging.warning("No data was scraped. Output CSV file will not be created.")

    def _save_to_csv(self, data, header):
        """
        Saves the scraped data to a CSV file.

        Args:
            data (list): A list of dictionaries, where each dictionary represents a row.
            header (list): A list of strings representing the CSV header.
        """
        try:
            with open(self.output_csv_path, mode='w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=header)
                writer.writeheader()
                for row in data:
                    # Ensure all header fields are present, fill with empty string if missing
                    full_row = {field: row.get(field, '') for field in header}
                    writer.writerow(full_row)
        except IOError as e:
            logging.error(f"Error saving data to '{self.output_csv_path}': {e}")

# Example Usage (requires a businesses.csv file)
if __name__ == "__main__":
    import datetime

    # Create a dummy businesses.csv for demonstration if it doesn't exist
    DUMMY_BUSINESSES_FILE = "businesses.csv"
    try:
        with open(DUMMY_BUSINESSES_FILE, 'x', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['name', 'url', 'notes'])
            writer.writerow(['Local Cafe', 'http://example.com/cafe', 'Check for weekend hours'])
            writer.writerow(['Bookstore', 'http://example.com/books', 'Often closes early on Sundays'])
            writer.writerow(['Pizza Place', 'http://example.com/pizza', 'Check for holiday specials'])
            writer.writerow(['NonExistent Shop', 'http://nonexistent.example.com/shop', 'This URL will fail'])
        print(f"Created dummy '{DUMMY_BUSINESSES_FILE}'. Please edit it with actual business names and URLs.")
    except FileExistsError:
        print(f"'{DUMMY_BUSINESSES_FILE}' already exists. Using existing file.")
    except Exception as e:
        print(f"Error creating dummy '{DUMMY_BUSINESSES_FILE}': {e}")


    # --- Important Note ---
    # The _extract_hours method is a very basic starting point.
    # For real-world use, you will need to:
    # 1. Inspect the HTML of your target websites.
    # 2. Identify common patterns for hours (e.g., specific CSS classes, IDs, table structures, keywords).
    # 3. Refine the selectors in the _extract_hours method accordingly.
    # 4. Consider using more advanced libraries if websites use JavaScript to load content.

    # Instantiate and run the scraper
    scraper = BusinessScraper(business_list_path=DUMMY_BUSINESSES_FILE, output_csv_path="business_hours_output.csv")
    scraper.scrape()

    print("\n--- Scraping process finished. ---")
    print("Please check 'business_hours_output.csv' for the results.")
    print("Remember to customize the 'scraper.py' file, especially the '_extract_hours' method,")
    print("to better target the specific websites you are monitoring.")