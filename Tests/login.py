from Tests.baseTest import baseTest
from Pages.homePage import HomePage
from Pages.login_page import LoginPage
import Variables


class TestLogin(baseTest):
    # Testing valid login
    def test_valid_login(self,logger):
        # rely on self.driver provided by baseTest's fixtures
        login_page = LoginPage(self.driver)
        login_page.navigate_to_login_page(logger)
        assert login_page.login_page_confirmation(logger), "Login page confirmation failed."
        login_page.login(Variables.login_user_1_email, Variables.password_user_1, logger)
        assert login_page.login_confirmation(logger), "Login confirmation failed."
        login_page.logout(logger)
        assert login_page.logout_confirmation(logger) , "Logout confirmation failed."

    def test_invalid_login(self,logger):
        login_page = LoginPage(self.driver)
        login_page.navigate_to_login_page(logger)
        assert login_page.login_page_confirmation(logger), "Login page confirmation failed."
        login_page.login(Variables.login_user_1_email, Variables.password_user_1, logger)
        assert not(login_page.login_confirmation(logger)), "Login successful with invalid credentials, which is unexpected."