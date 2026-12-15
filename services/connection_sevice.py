import yaml


class ConnectionService:
    def connect(self, device_data):
        self.name = device_data.name
        self.ip = device_data.ip
        self.username = device_data.username
        self.password = device_data.password
        self.device_type = device_data.device_type
        print(f"设备名称:{self.name}",
              f"ip地址:{self.ip}",
              f"用户名:{self.username}",
              f"密码:{self.password}",
              f"设备类型:{self.device_type}")