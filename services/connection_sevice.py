import yaml
from netmiko import ConnectHandler

class ConnectionService:
    def connect(self, device_data):
        connection = ConnectHandler(
        device_type=device_data.device_type,
        host = device_data.ip,
        username = device_data.username,
        password = device_data.password,
        )
        try:
            running_config = connection.send_command("display current-configuration")
            print(f"设备{device_data.name}连接成功")
            return running_config


        except Exception as e:
                print(f"无法获取设备{device_data.name}连接失败", {e})
        finally:
            connection.disconnect()




