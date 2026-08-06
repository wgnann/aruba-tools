#! /usr/bin/python3
from decouple import config
import json
import requests

class ArubaAPI:
    def __init__(self):
        self.config_path = config('CONFIG_PATH')
        self.host = config('CONDUCTOR_HOST')
        self.password = config('PASSWORD')
        self.username = config('USERNAME')
        self.cookies = False
        self.token = False

    def login(self):
        url = 'https://{host}:4343/v1/api/login'.format(host=self.host)
        data = {'username':self.username, 'password':self.password}
        response = requests.post(url, data=data)
        self.cookies = response.cookies
        tmp = json.loads(response.text)
        self.token = tmp["_global_result"]["X-CSRF-Token"]

    def apdatabase(self):
        url = 'https://{host}:4343/v1/configuration/object/apdatabase?config_path={config_path}&count=1000'.format(host=self.host, config_path=self.config_path)
        headers = {'X-CSRF-Token': self.token}
        response = requests.get(url, headers=headers, cookies=self.cookies)
        tmp = json.loads(response.text)
        return tmp

    def vapinfo(self):
        url = 'https://{host}:4343/v1/configuration/object/virtual_ap?config_path={config_path}'.format(host=self.host, config_path=self.config_path)
        headers = {'X-CSRF-Token': self.token}
        response = requests.get(url, headers=headers, cookies=self.cookies)
        tmp = json.loads(response.text)
        return tmp

#        url = 'https://{host}:4343/v1/configuration/showcommand?command=show%20provisioning-ap-list-webui&supressILI=true&@@1769187308200'
