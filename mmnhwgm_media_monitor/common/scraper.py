import logging
import selenium
import requests
from webdriver_manager.firefox import GeckoDriverManager
from fake_useragent import UserAgent


class Scraper:
    def __init__(self):
        self.session = requests.Session()
        self.driver_manager = self.set_driver_manager()

    def scrape(self, url: str) -> str:
        response = self.session.get(url)
        if response.status_code == 200:
            return response.text
        else:
            logging.error(f"Failed to retrieve {url}: {response.status_code}")
            return ""

    def set_driver_manager(self):
        return GeckoDriverManager().install()


    def setup_driver(headless=False, gecko_driver_manager=None, manual_user_agent=False):
        """Sets up a firefox driver instance with a random user agent and reusing gecko driver manager if provided."""
        options = selenium.webdriver.firefox.options.Options()
        if headless:
            # TODO: consider the headless option, not headless seems to scrape much much better but is annoying for computer use
            options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        if manual_user_agent:
            # Sometimes websites can flag a fake user agent becasue they're not current so retry with a manually created set
            user_agent = # TODO: need a list here
            options.add_argument(f"user-agent={user_agent}")
        else:
            # TODO: consider if we want to even use random user agents
            options.add_argument(f"user-agent={UserAgent().random}")
        try:
            if gecko_driver_manager is None:
                service = selenium.webdriver.firefox.service.Service(GeckoDriverManager().install())
            else:
                service = selenium.webdriver.firefox.service.Service(gecko_driver_manager)

            driver = selenium.webdriver.Firefox(options=options, service=service)
            return driver
        except Exception as e:
            raise