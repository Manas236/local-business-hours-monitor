"""
Configuration settings for the Local Business Hours Monitor project.
"""

# Base URL for the project if any overarching API or service is used.
# Currently unused but can be useful for future expansion.
BASE_URL = "https://localbusinessmonitor.example.com"

# List of target websites (URLs) to monitor.
# Each entry should be the URL of the 'Contact Us' or 'About Us' page.
# This list will be populated with actual local business URLs.
TARGET_BUSINESS_URLS = [
    "https://www.examplebakery.com/contact",
    "https://www.examplebookstore.net/about",
    "https://www.examplesmallcafe.org/info",
    # Add more business URLs here as needed
]

# Path to the CSV file where scraped data will be stored.
# This file will contain columns like 'Business Name', 'URL', 'Opening Hours', 'Closing Hours', 'Notes'.
DATA_FILE = "business_hours.csv"

# Keywords to look for when identifying operating hours information on a webpage.
# This list can be expanded to cover more variations.
HOUR_KEYWORDS = [
    "hours",
    "opening hours",
    "operating hours",
    "open",
    "close",
    "business hours",
    "mon", "tue", "wed", "thu", "fri", "sat", "sun",
    "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday",
]

# Common HTML tags that might contain business hours information.
# This helps narrow down the search within the HTML structure.
POTENTIAL_HOUR_TAGS = [
    "p", "div", "span", "li", "td", "h1", "h2", "h3", "h4", "h5", "h6", "strong", "b",
]

# User-Agent string to use for web requests.
# It's good practice to set a User-Agent to mimic a real browser and avoid being blocked.
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"

# Timeout in seconds for HTTP requests.
REQUEST_TIMEOUT = 10

# Maximum number of retries for a failed web request.
MAX_RETRIES = 3

# Delay in seconds between retries.
RETRY_DELAY = 2

# If using a specific data parsing library (e.g., BeautifulSoup), specify its version or
# any relevant configuration here. For now, assuming standard libraries are sufficient.
# BEAUTIFUL_SOUP_PARSER = "html.parser"

# Logging configuration (can be expanded)
LOG_FILE = "monitor.log"
LOG_LEVEL = "INFO" # e.g., DEBUG, INFO, WARNING, ERROR, CRITICAL