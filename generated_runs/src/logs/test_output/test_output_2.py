def test_positive_feature(page):
    page.goto("https://bank-buddy-crm-react.lovable.app/")
    page.bank_customer.click_customers()
    page.custmr.click_create_customer()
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
    page.custmr.click_create_customer()
    enter_full_name(page, "")  # Invalid: Empty name
    enter_email(page, "invalid-email")  # Invalid: Incorrect email format
    enter_phone_number(page, "123")  # Invalid: Too short phone number
    page.bank_add_customer.select_account_type("Standard")
    page.bank_add_customer.enter_address("123 Main St, Anytown, USA")
    page.bank_add_customer.enter_occupation("Software Engineer")
    page.bank_add_customer.enter_annual_income("75000")
    page.bank_add_customer.enter_initial_deposit("1000")
    page.bank_add_customer.click_add_customer()
    # Expect some form of validation error or rejection

def test_edge_feature(page):
    page.goto("https://bank-buddy-crm-react.lovable.app/")
    page.bank_customer.click_customers()
    page.custmr.click_create_customer()
    page.bank_add_customer.enter_full_name("John Doe")
    page.bank_add_customer.enter_email("john.doe@example.com")
    enter_phone_number(page, "123456789012345")  # Edge: Long phone number
    page.bank_add_customer.select_account_type("Standard")
    page.bank_add_customer.enter_address("123 Main St, Anytown, USA")
    page.bank_add_customer.enter_occupation("Software Engineer")
    enter_annual_income(page, "999999999")  # Edge: Large income value
    page.bank_add_customer.enter_initial_deposit("1000")
    page.bank_add_customer.click_add_customer()
    # Expect stable behavior with edge values