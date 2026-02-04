"""Auto-fill agent for product launch platforms using Playwright."""

import json
import time
from pathlib import Path
from playwright.sync_api import sync_playwright, Page, Browser


class ProductAutoFiller:
    """Automatically fills submission forms on product launch platforms."""

    def __init__(self, config_path: str = "my_product.json"):
        """Initialize with product config."""
        self.config_path = Path(config_path)
        self.product = self._load_config()
        self.browser: Browser = None
        self.page: Page = None

    def _load_config(self) -> dict:
        """Load product configuration from JSON file."""
        if not self.config_path.exists():
            raise FileNotFoundError(
                f"Config file not found: {self.config_path}\n"
                "Please edit 'my_product.json' with your product info first."
            )
        with open(self.config_path) as f:
            return json.load(f)

    def _get(self, *keys, default=""):
        """Safely get nested config value."""
        data = self.product
        for key in keys:
            if isinstance(data, dict) and key in data:
                data = data[key]
            else:
                return default
        return data or default

    def start_browser(self, headless: bool = False):
        """Start the browser."""
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=headless)
        self.context = self.browser.new_context()
        self.page = self.context.new_page()
        print("Browser started. You'll see forms being filled automatically.")
        print("Review each form and click Submit when ready.\n")

    def close_browser(self):
        """Close the browser."""
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()

    def wait_for_user(self, message: str = "Press Enter when done with this platform..."):
        """Wait for user to confirm they're done."""
        input(f"\n>>> {message}")

    def fill_input(self, selector: str, value: str, delay: int = 50):
        """Fill an input field if it exists."""
        try:
            element = self.page.query_selector(selector)
            if element:
                element.fill(value)
                return True
        except Exception:
            pass
        return False

    def fill_textarea(self, selector: str, value: str):
        """Fill a textarea if it exists."""
        return self.fill_input(selector, value)

    def click_if_exists(self, selector: str):
        """Click an element if it exists."""
        try:
            element = self.page.query_selector(selector)
            if element:
                element.click()
                return True
        except Exception:
            pass
        return False

    def type_text(self, selector: str, value: str, delay: int = 30):
        """Type text into a field (slower, more human-like)."""
        try:
            element = self.page.query_selector(selector)
            if element:
                element.type(value, delay=delay)
                return True
        except Exception:
            pass
        return False

    # =========================================================================
    # Platform-specific auto-fill methods
    # =========================================================================

    def fill_producthunt(self):
        """Auto-fill Product Hunt submission form."""
        print("\n" + "="*50)
        print("PRODUCT HUNT")
        print("="*50)
        print("Opening Product Hunt...")
        print("NOTE: You need to be logged in first!")

        self.page.goto("https://www.producthunt.com/posts/new")
        time.sleep(2)

        # Try to fill common form fields
        name = self._get("product", "name")
        tagline = self._get("product", "tagline")
        url = self._get("product", "website_url")
        description = self._get("product", "description")

        # Product Hunt form selectors (may change over time)
        self.fill_input('input[name="name"]', name)
        self.fill_input('input[name="tagline"]', tagline)
        self.fill_input('input[name="url"]', url)
        self.fill_textarea('textarea[name="description"]', description)

        print(f"Product: {name}")
        print(f"Tagline: {tagline}")
        print(f"URL: {url}")
        print("\nPlease review the form, add images, and click Submit.")
        self.wait_for_user()

    def fill_uneed(self):
        """Auto-fill Uneed submission form."""
        print("\n" + "="*50)
        print("UNEED")
        print("="*50)

        self.page.goto("https://www.uneed.best/submit-a-tool")
        time.sleep(2)

        name = self._get("product", "name")
        url = self._get("product", "website_url")
        description = self._get("product", "description")
        tagline = self._get("product", "tagline")

        # Try common selectors
        self.fill_input('input[placeholder*="name" i]', name)
        self.fill_input('input[placeholder*="url" i]', url)
        self.fill_input('input[type="url"]', url)
        self.fill_textarea('textarea', description)

        print(f"Product: {name}")
        print(f"URL: {url}")
        print("\nPlease review and submit.")
        self.wait_for_user()

    def fill_betalist(self):
        """Auto-fill BetaList submission form."""
        print("\n" + "="*50)
        print("BETALIST")
        print("="*50)

        self.page.goto("https://betalist.com/submit")
        time.sleep(2)

        name = self._get("product", "name")
        url = self._get("product", "website_url")
        tagline = self._get("product", "tagline")
        description = self._get("product", "description")
        email = self._get("maker", "email")

        self.fill_input('input[name*="name" i]', name)
        self.fill_input('input[name*="url" i]', url)
        self.fill_input('input[type="url"]', url)
        self.fill_input('input[name*="tagline" i]', tagline)
        self.fill_input('input[name*="email" i]', email)
        self.fill_input('input[type="email"]', email)
        self.fill_textarea('textarea', description)

        print(f"Product: {name}")
        print(f"URL: {url}")
        print("\nPlease review and submit.")
        self.wait_for_user()

    def fill_saashub(self):
        """Auto-fill SaaSHub submission form."""
        print("\n" + "="*50)
        print("SAASHUB")
        print("="*50)

        self.page.goto("https://www.saashub.com/submit")
        time.sleep(2)

        name = self._get("product", "name")
        url = self._get("product", "website_url")
        description = self._get("product", "description")

        self.fill_input('input[name*="name" i]', name)
        self.fill_input('input[name*="url" i]', url)
        self.fill_input('input[type="url"]', url)
        self.fill_textarea('textarea', description)

        print(f"Product: {name}")
        print(f"URL: {url}")
        print("\nPlease review and submit.")
        self.wait_for_user()

    def fill_indiehackers(self):
        """Auto-fill Indie Hackers product page."""
        print("\n" + "="*50)
        print("INDIE HACKERS")
        print("="*50)
        print("NOTE: You need to be logged in first!")

        self.page.goto("https://www.indiehackers.com/products/new")
        time.sleep(2)

        name = self._get("product", "name")
        url = self._get("product", "website_url")
        tagline = self._get("product", "tagline")

        self.fill_input('input[name*="name" i]', name)
        self.fill_input('input[name*="url" i]', url)
        self.fill_input('input[name*="tagline" i]', tagline)

        print(f"Product: {name}")
        print(f"URL: {url}")
        print("\nPlease review and submit.")
        self.wait_for_user()

    def fill_devhunt(self):
        """Auto-fill DevHunt submission form."""
        print("\n" + "="*50)
        print("DEVHUNT")
        print("="*50)
        print("NOTE: Requires GitHub login!")

        self.page.goto("https://devhunt.org")
        time.sleep(2)

        name = self._get("product", "name")
        github = self._get("optional", "github_url")

        print(f"Product: {name}")
        print(f"GitHub: {github}")
        print("\nPlease log in with GitHub and submit your tool.")
        self.wait_for_user()

    def fill_microlaunch(self):
        """Auto-fill Micro Launch submission form."""
        print("\n" + "="*50)
        print("MICRO LAUNCH")
        print("="*50)

        self.page.goto("https://microlaunch.net/submit")
        time.sleep(2)

        name = self._get("product", "name")
        url = self._get("product", "website_url")
        tagline = self._get("product", "tagline")
        description = self._get("product", "description")

        self.fill_input('input[placeholder*="name" i]', name)
        self.fill_input('input[placeholder*="url" i]', url)
        self.fill_input('input[type="url"]', url)
        self.fill_input('input[placeholder*="tagline" i]', tagline)
        self.fill_textarea('textarea', description)

        print(f"Product: {name}")
        print(f"URL: {url}")
        print("\nPlease review and submit.")
        self.wait_for_user()

    def fill_fazier(self):
        """Auto-fill Fazier submission form."""
        print("\n" + "="*50)
        print("FAZIER")
        print("="*50)

        self.page.goto("https://fazier.com/submit")
        time.sleep(2)

        name = self._get("product", "name")
        url = self._get("product", "website_url")
        description = self._get("product", "description")

        self.fill_input('input[placeholder*="name" i]', name)
        self.fill_input('input[type="url"]', url)
        self.fill_textarea('textarea', description)

        print(f"Product: {name}")
        print(f"URL: {url}")
        print("\nPlease review and submit.")
        self.wait_for_user()

    def fill_ailaunch(self):
        """Auto-fill AI Launch submission form."""
        print("\n" + "="*50)
        print("AI LAUNCH")
        print("="*50)

        if not self._get("optional", "is_ai_product"):
            print("Skipping - your product is not marked as an AI product.")
            print("Edit my_product.json and set is_ai_product to true if needed.")
            return

        self.page.goto("https://www.ailaunch.ai/submit")
        time.sleep(2)

        name = self._get("product", "name")
        url = self._get("product", "website_url")
        description = self._get("product", "description")

        self.fill_input('input[placeholder*="name" i]', name)
        self.fill_input('input[type="url"]', url)
        self.fill_textarea('textarea', description)

        print(f"Product: {name}")
        print(f"URL: {url}")
        print("\nPlease review and submit.")
        self.wait_for_user()

    def fill_generic(self, name: str, url: str):
        """Generic form filler for platforms."""
        print(f"\n" + "="*50)
        print(name.upper())
        print("="*50)

        self.page.goto(url)
        time.sleep(2)

        product_name = self._get("product", "name")
        product_url = self._get("product", "website_url")
        description = self._get("product", "description")
        tagline = self._get("product", "tagline")
        email = self._get("maker", "email")

        # Try various common selectors
        selectors_name = ['input[name*="name" i]', 'input[placeholder*="name" i]', '#name', '[id*="name" i]']
        selectors_url = ['input[type="url"]', 'input[name*="url" i]', 'input[placeholder*="url" i]', '#url', '#website']
        selectors_desc = ['textarea', 'textarea[name*="desc" i]', '#description']
        selectors_email = ['input[type="email"]', 'input[name*="email" i]']
        selectors_tagline = ['input[name*="tagline" i]', 'input[placeholder*="tagline" i]']

        for sel in selectors_name:
            if self.fill_input(sel, product_name):
                break

        for sel in selectors_url:
            if self.fill_input(sel, product_url):
                break

        for sel in selectors_desc:
            if self.fill_textarea(sel, description):
                break

        for sel in selectors_email:
            if self.fill_input(sel, email):
                break

        for sel in selectors_tagline:
            if self.fill_input(sel, tagline):
                break

        print(f"Product: {product_name}")
        print(f"URL: {product_url}")
        print("\nPlease review the form and submit manually.")
        self.wait_for_user()

    def run_all(self):
        """Run auto-fill for all platforms."""
        print("\n" + "="*60)
        print("   PRODUCT LAUNCH AUTO-FILLER")
        print("="*60)
        print(f"\nProduct: {self._get('product', 'name')}")
        print(f"URL: {self._get('product', 'website_url')}")
        print("\nThis will open each platform and auto-fill your info.")
        print("You'll need to review each form and click Submit.\n")

        input("Press Enter to start...")

        self.start_browser(headless=False)

        try:
            # High priority platforms
            self.fill_producthunt()
            self.fill_uneed()

            # Medium priority
            self.fill_microlaunch()
            self.fill_indiehackers()
            self.fill_saashub()
            self.fill_betalist()

            # Generic fills for others
            self.fill_generic("LaunchIgniter", "https://launchigniter.com/submit")
            self.fill_generic("Foundrlist", "https://www.foundrlist.com/submit")
            self.fill_generic("LaunchDirectories", "https://launchdirectories.com/submit")
            self.fill_generic("DirectoryHunt", "https://directoryhunt.com/submit")

            # Special platforms
            self.fill_devhunt()
            self.fill_fazier()
            self.fill_ailaunch()
            self.fill_generic("AI Tools Online", "https://www.ai-tools-online.com/submit")

            print("\n" + "="*60)
            print("   ALL DONE!")
            print("="*60)
            print("\nYou've gone through all 14 platforms.")
            print("Check your email for confirmation from each platform.")

        finally:
            self.close_browser()


def main():
    """Main entry point."""
    import sys

    config_file = "my_product.json"
    if len(sys.argv) > 1:
        config_file = sys.argv[1]

    filler = ProductAutoFiller(config_file)
    filler.run_all()


if __name__ == "__main__":
    main()
