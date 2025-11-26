import pytest
import csv
import os
from practice_page import PracticePage


# --- HELPER FUNCTION TO READ CSV ---
def get_data_from_csv():
    """
    Reads the CSV file and returns a list of tuples.
    Example: [('Alice', 'a@a.com', 'Volvo'), ('Bob', '...', '...')]
    """
    data_list = []
    csv_file_path = "test_data.csv"

    # Check if file exists to avoid confusing errors
    if not os.path.exists(csv_file_path):
        raise FileNotFoundError(f"Could not find {csv_file_path}")

    with open(csv_file_path, newline="") as csvfile:
        reader = csv.reader(csvfile)
        next(reader)  # SKIP THE HEADER ROW
        for row in reader:
            # Add the row to our list (row is a list like ['Alice', 'email', 'Volvo'])
            data_list.append(tuple(row))

    return data_list


# --- THE TEST ---
# @pytest.mark.parametrize("variable_names", data_source)
@pytest.mark.parametrize("name_data, email_data, car_data", get_data_from_csv())
def test_form_submission_data_driven(driver, name_data, email_data, car_data):
    """
    This test runs 3 times because there are 3 rows in the CSV.
    Pytest automatically injects the arguments from the CSV.
    """

    # 1. Open Page
    html_file = os.path.abspath("practice_page.html")
    driver.get(f"file://{html_file}")

    # 2. Initialize Page Object
    page = PracticePage(driver)

    print(f"\nRunning test for: {name_data}")

    # 3. Use the Data from CSV
    print(f"Step 1: Filling Form with {name_data}...")
    page.fill_form(name_data, email_data)

    print(f"Step 2: Selecting Car {car_data}...")
    page.select_car(car_data)

    # 4. Verification (Just ensuring no errors occur)
    assert page.is_element_visible(page.SUBMIT_BTN)