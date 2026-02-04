import requests

class TestApi:

    def test_users(self, app_url):
        resp = requests.get(app_url)
