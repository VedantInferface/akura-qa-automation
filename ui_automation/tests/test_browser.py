from playwright.sync_api import Page , expect

def test_akura_application_loads(page:Page , app_base_url:str):
    page.goto(app_base_url)
    
    print(f"Application URL:{page.url}")
    print(f"Page title: {page.title()}")
    
    expect(page.get_by_role("form", name="primary-form")).to_be_visible()
    
    expect(page.get_by_role("textbox", name="Email address")).to_be_visible()

    