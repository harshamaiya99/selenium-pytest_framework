import pytest
import csv
import os
from practice_page import PracticePage


# --- HELPER: Read CSV ---
def get_data_from_csv():
    data_list = []
    csv_file_path = "test_data.csv"
    if not os.path.exists(csv_file_path):
        return []
    with open(csv_file_path, newline="") as csvfile:
        reader = csv.reader(csvfile)
        next(reader)  # Skip header
        for row in reader:
            data_list.append(tuple(row))
    return data_list


# --- SINGLE COMPREHENSIVE TEST ---
@pytest.mark.parametrize("name_data, email_data, car_data", get_data_from_csv())
def test_all_features_data_driven(driver, name_data, email_data, car_data):
    """
    For every row in the CSV, this test will:
    1. Open the page
    2. Fill out the form & select car (using CSV data)
    3. Test the Explicit Wait
    4. Test the Pop-up Alert
    5. Test the iFrame
    6. Test the New Window/Tab
    """
    # 1. Open Page
    html_file = os.path.abspath("practice_page.html")
    driver.get(f"file://{html_file}")

    page = PracticePage(driver)
    print(f"\n--- Running Full UI Test for: {name_data} ---")

    # 2. Form & Dropdowns (Data Driven Steps)
    page.fill_form(name_data, email_data)
    page.select_car_and_terms(car_data)

    # 3. Explicit Wait Feature
    # (We verify the text "HELLO WORLD" appears after the delay)
    hidden_text = page.test_explicit_wait_feature()
    assert "HELLO WORLD" in hidden_text, f"Wait failed for {name_data}"

    # 4. Alert Feature
    # (We verify the alert text contains "Selenium Alert")
    alert_text = page.test_alert_feature()
    assert "Selenium Alert" in alert_text, f"Alert failed for {name_data}"

    # 5. iFrame Feature
    # (We verify the button inside the iframe is visible)
    btn_inside_frame = page.test_iframe_feature()
    assert btn_inside_frame is True, f"iFrame check failed for {name_data}"

    # 6. Windows/Tabs Feature
    # (We verify the new tab opens Google)
    title, url = page.test_window_feature()
    assert "Google" in title, f"Window switch failed for {name_data}"

    print(f"--- All features passed for {name_data} ---\n")