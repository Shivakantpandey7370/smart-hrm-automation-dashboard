
from selenium import webdriver

from app.utils.logger import logger


def create_driver():

    driver = None

    try:

        logger.info("Initializing Chrome browser")

        driver = webdriver.Chrome()

        driver.maximize_window()

        driver.set_page_load_timeout(30)

        logger.info(
            "Chrome browser initialized successfully"
        )

        return driver

    except Exception:

        logger.exception(
            "Failed to initialize Chrome browser"
        )

        if driver is not None:

            try:

                driver.quit()

            except Exception:

                logger.exception(
                    "Browser cleanup failed"
                )

        raise


if __name__ == "__main__":

    driver = create_driver()

    try:

        driver.get(
            "https://opensource-demo.orangehrmlive.com"
        )

        logger.info("Website opened")

        logger.info("Page Title: %s", driver.title)

        logger.info("Current URL: %s", driver.current_url)

        input("Press Enter to close the browser...")

    except Exception:

        logger.exception("Browser testing failed")

    finally:

        driver.quit()

        logger.info("Browser closed")
