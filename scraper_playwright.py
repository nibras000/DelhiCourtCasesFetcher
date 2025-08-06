from playwright.sync_api import sync_playwright

def fetch_case_data_playwright(case_type, case_number, filing_year):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        print("[INFO] Loading court form...")
        page.goto("https://delhihighcourt.nic.in/app/get-case-type-status", timeout=60000)

        try:
            print("[INFO] Waiting for case number input...")
            page.wait_for_selector("#case_number", timeout=10000)

            print("[INFO] Filling form...")
            page.fill("#case_number", str(case_number))
            page.select_option("#case_type", label=case_type)
            page.select_option("#case_year", str(filing_year))

            captcha_text = page.locator("#captcha-code").inner_text().strip()
            print(f"[INFO] CAPTCHA found: {captcha_text}")
            page.fill("#captchaInput", captcha_text)

            print("[INFO] Submitting form...")
            page.click('#search')

            print("[INFO] Waiting for result table...")
            page.wait_for_selector("#caseTable", timeout=10000)

            print("[INFO] Parsing result...")
            rows = page.locator('#caseTable tbody tr')
            if rows.count() == 0:
                raise Exception("No case rows found")

# Get all cells
            row = rows.nth(0)  # Get the first row (there's only one case result row expected)

            cells = row.locator("td")

            # Debug: Print all cell contents
            for i in range(cells.count()):
                print(f"Cell {i}: {cells.nth(i).inner_text()}")

            diary_case = cells.nth(1).inner_text().strip()
            petitioner_vs_respondent = cells.nth(2).inner_text().strip()
            listing_date_info = cells.nth(3).inner_text().strip()

            data = {
                "case_number": diary_case,
                "petitioner_vs_respondent": petitioner_vs_respondent,
                "listing_info": listing_date_info,
            }

            print("[SUCCESS] Data fetched:", data)
            browser.close()
            return data, "success"

        except Exception as e:
            print("[ERROR] Something went wrong:", str(e))
            print("[DEBUG] Printing page content for analysis...\n")
            print(page.content()[:1000])  # Print first 1000 characters of page
            browser.close()
            raise Exception("Form failed or table not loaded.")
