def test_positive_feature(page):
    page.goto("https://bank-buddy-crm-react.lovable.app/")
    page.bank_customer.click_customers()
    page.bank_customer.click_add_new_customer()
    page.bank_add_customer.enter_full_name("John Doe")
    page.bank_add_customer.enter_email("john.doe@example.com")
    page.bank_add_customer.enter_phone_number("1234567890")
    page.bank_add_customer.select_account_type("Standard")
    page.bank_add_customer.enter_address("123 Main St, Anytown, USA")
    page.bank_add_customer.enter_occupation("Software Engineer")
    page.bank_add_customer.enter_annual_income("75000")
    page.bank_add_customer.enter_initial_deposit("1000")
    page.bank_add_customer.click_add_customer()

def test_negative_feature(page):
    page.goto("https://bank-buddy-crm-react.lovable.app/")
    page.bank_customer.click_customers()
    page.bank_customer.click_add_new_customer()
    enter_full_name(page, "")  # Invalid: Empty name
    enter_email(page, "invalid-email")  # Invalid: Incorrect email format
    enter_phone_number(page, "123")  # Invalid: Too short phone number
    page.bank_add_customer.select_account_type("Standard")
    enter_address(page, "")  # Invalid: Empty address
    enter_occupation(page, "")  # Invalid: Empty occupation
    enter_annual_income(page, "-1000")  # Invalid: Negative income
    enter_initial_deposit(page, "-500")  # Invalid: Negative deposit
    page.bank_add_customer.click_add_customer()
    # Assuming the form should not submit, and the user remains on the same page

def test_edge_feature(page):
    page.goto("https://bank-buddy-crm-react.lovable.app/")
    page.bank_customer.click_customers()
    page.bank_customer.click_add_new_customer()
    enter_full_name(page, "A" * 255)  # Edge: Maximum length name
    page.bank_add_customer.enter_email("edge.case@example.com")
    enter_phone_number(page, "9999999999")  # Edge: Valid but boundary phone number
    page.bank_add_customer.select_account_type("Standard")
    enter_address(page, "B" * 255)  # Edge: Maximum length address
    enter_occupation(page, "C" * 100)  # Edge: Maximum length occupation
    enter_annual_income(page, "999999999")  # Edge: Large income value
    enter_initial_deposit(page, "0")  # Edge: Minimum deposit
    page.bank_add_customer.click_add_customer()