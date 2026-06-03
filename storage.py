import csv
import os

class Storage:
    """
    Manages the storage and retrieval of business operating hours data to a CSV file.
    """

    def __init__(self, filename="business_hours.csv"):
        """
        Initializes the Storage object.

        Args:
            filename (str): The name of the CSV file to use for storage.
                            Defaults to "business_hours.csv".
        """
        self.filename = filename
        self.fieldnames = ["business_name", "url", "opening_hours", "closing_hours", "special_hours", "last_checked"]
        self._initialize_file()

    def _initialize_file(self):
        """
        Ensures the CSV file exists and has the correct header row.
        If the file does not exist, it will be created.
        If it exists but is empty, the header row will be written.
        """
        if not os.path.exists(self.filename):
            with open(self.filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=self.fieldnames)
                writer.writeheader()
        elif os.path.getsize(self.filename) == 0:
            with open(self.filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=self.fieldnames)
                writer.writeheader()

    def save_business_data(self, business_data):
        """
        Saves or updates business operating hours data to the CSV file.

        This method will append a new row if the business_name does not exist,
        or update the existing row if the business_name is already present.

        Args:
            business_data (dict): A dictionary containing business data.
                                  Expected keys: "business_name", "url",
                                  "opening_hours", "closing_hours", "special_hours",
                                  and "last_checked".
        """
        if not all(key in business_data for key in self.fieldnames):
            raise ValueError(f"Missing required keys in business_data. Expected: {self.fieldnames}")

        updated = False
        rows = []
        with open(self.filename, 'r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                if row["business_name"] == business_data["business_name"]:
                    rows.append(business_data)
                    updated = True
                else:
                    rows.append(row)

        if not updated:
            rows.append(business_data)

        with open(self.filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=self.fieldnames)
            writer.writerows(rows)

    def get_all_business_data(self):
        """
        Retrieves all business data from the CSV file.

        Returns:
            list: A list of dictionaries, where each dictionary represents a business's data.
                  Returns an empty list if the file is empty or only contains headers.
        """
        data = []
        with open(self.filename, 'r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                data.append(row)
        return data

    def get_business_data_by_name(self, business_name):
        """
        Retrieves data for a specific business by its name.

        Args:
            business_name (str): The name of the business to retrieve data for.

        Returns:
            dict or None: A dictionary containing the business's data if found,
                          otherwise None.
        """
        with open(self.filename, 'r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                if row["business_name"] == business_name:
                    return row
        return None

    def remove_business_data(self, business_name):
        """
        Removes data for a specific business from the CSV file.

        Args:
            business_name (str): The name of the business to remove.

        Returns:
            bool: True if the business data was found and removed, False otherwise.
        """
        rows = []
        removed = False
        with open(self.filename, 'r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                if row["business_name"] == business_name:
                    removed = True
                else:
                    rows.append(row)

        if removed:
            with open(self.filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=self.fieldnames)
                writer.writerows(rows)
        return removed

    def clear_all_data(self):
        """
        Clears all data from the CSV file, keeping only the header row.
        """
        with open(self.filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=self.fieldnames)
            writer.writeheader()