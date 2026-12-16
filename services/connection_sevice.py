import yaml
from netmiko import ConnectHandler
#
class ConnectionService():
    def connect1(self, device_data1):
        connection = None
        try:
            connection = ConnectHandler(
            device_type=device_data1.device_type,
            host = device_data1.ip,
            username = device_data1.username,
            password = device_data1.password,
            )

            running_config = connection.send_command("display current-configuration")
            print(f"设备{device_data1.name}连接成功")
            # print(f"设备{device_data1.name}的运行配置如下：\n{running_config}")
            return running_config


        except Exception as e:
            print(f"无法获取设备{device_data1.name}连接失败, {e}")
            return None

        finally:
            if connection is not None:
                connection.disconnect()




