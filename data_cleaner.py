import csv
from typing import List, Dict, Optional

class DataCleaner:
    """
    A class to clean and validate scraped business hours data.

    This class provides methods to standardize and sanitize extracted operating hours
    information, ensuring consistency and usability for storage and analysis.
    """

    def __init__(self):
        """Initializes the DataCleaner."""
        pass

    def clean_hours_data(self, raw_data: List[Dict[str, Optional[str]]]) -> List[Dict[str, str]]:
        """
        Cleans and standardizes a list of dictionaries containing raw business hours data.

        Args:
            raw_data: A list of dictionaries, where each dictionary represents a
                      business and its scraped hours. Expected keys include:
                      'business_name', 'opening_hours', 'closing_hours',
                      'special_hours', 'notes'. Values can be None.

        Returns:
            A list of dictionaries with cleaned and standardized data.
            All values are converted to strings and None values are replaced with empty strings.
        """
        cleaned_data = []
        for record in raw_data:
            cleaned_record = {}
            for key, value in record.items():
                if value is None:
                    cleaned_record[key] = ""
                else:
                    # Ensure all values are strings for consistency, strip whitespace
                    cleaned_record[key] = str(value).strip()
            cleaned_data.append(cleaned_record)
        return cleaned_data

    def validate_business_name(self, business_name: str) -> bool:
        """
        Validates if a business name is not empty.

        Args:
            business_name: The name of the business.

        Returns:
            True if the business name is valid (not empty), False otherwise.
        """
        return bool(business_name and business_name.strip())

    def validate_hours_format(self, hours_string: str) -> bool:
        """
        Provides a basic validation for the format of operating hours.
        This is a placeholder and can be extended with more sophisticated regex
        or parsing for specific time formats (e.g., HH:MM AM/PM, 24-hour).

        Args:
            hours_string: The string representing opening or closing hours.

        Returns:
            True if the hours string appears to be in a reasonable format,
            False otherwise. This current implementation only checks if it's not empty.
        """
        return bool(hours_string and hours_string.strip())

    def write_to_csv(self, data: List[Dict[str, str]], filename: str = "business_hours.csv") -> None:
        """
        Writes the cleaned business hours data to a CSV file.

        Args:
            data: A list of dictionaries containing the cleaned business hours data.
            filename: The name of the CSV file to write to. Defaults to "business_hours.csv".
        """
        if not data:
            print("No data to write to CSV.")
            return

        keys = data[0].keys()
        with open(filename, 'w', newline='', encoding='utf-8') as output_file:
            dict_writer = csv.DictWriter(output_file, fieldnames=keys)
            dict_writer.writeheader()
            dict_writer.writerows(data)
        print(f"Successfully wrote data to {filename}")

    def read_from_csv(self, filename: str = "business_hours.csv") -> List[Dict[str, str]]:
        """
        Reads business hours data from a CSV file.

        Args:
            filename: The name of the CSV file to read from. Defaults to "business_hours.csv".

        Returns:
            A list of dictionaries, where each dictionary represents a business's data.
            Returns an empty list if the file is not found or is empty.
        """
        try:
            with open(filename, 'r', encoding='utf-8') as input_file:
                reader = csv.DictReader(input_file)
                data = list(reader)
                return data
        except FileNotFoundError:
            print(f"Error: File '{filename}' not found.")
            return []
        except Exception as e:
            print(f"An error occurred while reading '{filename}': {e}")
            return []