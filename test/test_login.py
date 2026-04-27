from pages.login_page import LoginPage
from playwright.sync_api import expect

def test_login_success(page):
    login_page = LoginPage(page)

    login_page.goto()
    login_page.login("tomsmith", "SuperSecretPassword!")

    expect(login_page.get_message()).to_contain_text("secure area")

def test_login_fail(page):
    login_page = LoginPage(page)

    login_page.goto()
    login_page.login("tomsmiltg", "wrongpassword")

    expect(login_page.get_message()).to_contain_text("invalid")

def test_empty_password(page):
    login_page = LoginPage(page)

    login_page.goto()
    login_page.login("tomsmith", "")

    expect(login_page.get_message()).to_contain_text("invalid")

def test_empty_username(page):
    login_page = LoginPage(page)

    login_page.goto()
    login_page.login("", "SuperSecretPassword!")

    expect(login_page.get_message()).to_contain_text("invalid")