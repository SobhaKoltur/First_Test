from Tests.baseTest import baseTest
from Pages.homePage import HomePage
from Pages.registerPage import registerPage
import Variables as var


class TestLogin(baseTest):

    def test_register_user(self,logger):
        # rely on self.driver provided by baseTest's fixtures
        register_page = registerPage(self.driver)
        register_page.navigate_to_register_page(logger)
        assert register_page.register_page_confirmation(logger), "Register page confirmation failed."
        register_page.register(var.first_name, var.last_name,var.generate_email(), var.telephone,var.password, var.subscribe, logger)
        assert register_page.registration_confirmation(logger), "Registration confirmation failed."