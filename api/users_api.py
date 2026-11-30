"""Users endpoint library built on ApiClient."""
from api.api_client import ApiClient
from api.models import CreateUserRequest, CreateUserResponse, UsersPage
from utils.config_reader import Config
from utils.data_sources import read_api_checks


class UsersApi:
    def __init__(self):
        self.client = ApiClient()
        self.path = Config.get("api", "users_path")

    @staticmethod
    def configured_pages():
        """Page numbers (query parameter values) come from the config file."""
        return [int(p) for p in Config.get("api", "pages").split(",")]

    def get_users(self, page, expected_status=200):
        response = self.client.get(self.path, params={Config.get("api", "page_param"): page},
                                   expected_status=expected_status)
        return UsersPage.from_json(response.json())

    def get_all_users(self):
        """Fetch every page; the expected status for each page comes from the CSV data file."""
        users = []
        for page, expected_status in read_api_checks():
            users.extend(self.get_users(page, expected_status).data)
        return users

    def create_user(self, first_name, last_name):
        response = self.client.post(self.path + "/", CreateUserRequest(first_name, last_name).to_json())
        return CreateUserResponse.from_json(response.json())
