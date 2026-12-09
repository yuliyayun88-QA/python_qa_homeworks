import requests

from config import api_key


class ProjectApi:
    def __init__(self, url):
        self.url = url
        self.headers = {
            "Authorization": "Bearer " + api_key,
            "Content-Type": "application/json"
        }

    def create_project(self, title=None):
        body = {}
        if title is not None:
            body["title"] = title
        resp = requests.post(
            self.url + "/projects", json=body, headers=self.headers)
        return resp

    def get_project(self, id):
        resp = requests.get(
            self.url + "/projects/" + str(id), headers=self.headers)
        return resp

    def update_project(self, id, new_title):
        body = {"title": new_title}
        resp = requests.put(
            self.url + "/projects/" + str(id), json=body, headers=self.headers)
        return resp

    def delete_project(self, id):
        resp = requests.delete(
            self.url + "/projects/" + str(id), headers=self.headers)
        return resp
