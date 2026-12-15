import ipaddress
from os import name
import yaml

class Device_model():
    def __init__(self,name,ip,username,password,device_type):
        self.name = name
        self.ip = ip
        self.username = username
        self.password = password
        self.device_type =device_type



