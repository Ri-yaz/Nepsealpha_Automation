
import time
import pytest

from pages.home_page import HomePage


@pytest.mark.functional
def test_visit_all_topbar_links(driver):

    home = HomePage(driver)
    home.load_homepage()

    original_tab = driver.current_window_handle

    for name, destination in home.get_topbar_link_targets():

        print(f"\nOpening: {name}")

        assert destination, (
            f"{name} does not have a valid link"
        )

        print("Destination:", destination)

        # Open destination in a new tab
        driver.switch_to.new_window("tab")
        driver.get(destination)

        print(f"{name} opened successfully.")

        # Keep the destination open for 3 seconds
        time.sleep(3)

        print(f"Closing: {name}")

        # Close destination tab
        driver.close()

        # Return to original homepage tab
        driver.switch_to.window(original_tab)

        print(f"Completed: {name}")

    print("\nAll four topbar links visited successfully.")
