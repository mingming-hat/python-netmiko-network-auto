#先装模块包pip install netmiko pyyaml pymysql
import os.path
from netmiko import ConnectHandler
from datetime import datetime
#定义一个函数形参，出入信息，把设备信息传入函数中
def backups_device(device_info):
    device = {
        'device_type': device_info["device_type"],
        'host': device_info["ip"],
        'username': device_info["username"],
        'password': device_info["password"],
    }
    #异常兜底
    try:
        name = device_info['name']
        #把设备信息传入ConnectHandler中，建立连接
        with ConnectHandler(**device) as conn:
            #发送命令，把结果存在output
            output = conn.send_command("display current-configuration")
            now_str = datetime.now().strftime("%Y%m%d_%H%M%S")

        if not os.path.exists("backup"):
            os.makedirs("backup")
        with open(f"backup/{name}_{now_str}_config.txt","w",encoding="utf-8") as f:
            f.write(output)
        print(f"{name}交换机备份成功")
        return {
            "设备名": name,
            "ip地址": device_info["ip"],
            "结果": "成功",
            "备份文件路径": f"backup/{name}_{now_str}_config.txt",
            "失败原因": "",
        }
    except Exception as e:
        print(f"{name}交换机备份失败,掉线{e}")
        return {
            "设备名": name,
            "ip地址": device_info["ip"],
            "结果": "失败",
            "备份文件路径": "",
            "失败原因": str(e),
        }
