#先装模块包pip install netmiko pyyaml pymysql
from netmiko import ConnectHandler
from datetime import datetime
def backups_device(device_info):
    device = {
        'device_type': device_info["device_type"],
        'host': device_info["ip"],
        'username': device_info["username"],
        'password': device_info["password"],
    }
    try:
        name = device_info['name']
        with ConnectHandler(**device) as conn:
            output = conn.send_command("display current-configuration")
            now_str = datetime.now().strftime("%Y%m%d_%H%M%S")

        with open(f"backup/{name}_{now_str}_config.txt","w",encoding="utf-8") as f:
            f.write(output)
        print(f"{name}交换机备份成功")
    except Exception as e:
        print(f"{name}交换机备份失败,掉线")
