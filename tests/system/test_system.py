import pytest
from pages.login_page import LoginPage

def test_shop_catalog_and_navigation_flow(page, setup_config):
    """Системний тест (E2E): Навігація, фільтрація за категоріями та перехід до картки товару"""
    login_page = LoginPage(page)
    

    login_page.navigate(setup_config["base_url"])
    

    page.wait_for_selector(".card-title a")
    

    page.click("a.list-group-item:has-text('Laptops')")
    

    first_product_link = page.locator(".card-title a").first
    first_product_link.wait_for(state="visible", timeout=10000)
    

    catalog_container = page.locator("#tbodyid")
    assert catalog_container.is_visible()
  
    expected_product_name = first_product_link.inner_text()
    first_product_link.click()
    
   
    product_title_locator = page.locator(".name")
    product_title_locator.wait_for(state="visible", timeout=10000)
    
    assert "prod.html" in page.url
    assert product_title_locator.inner_text() == expected_product_name