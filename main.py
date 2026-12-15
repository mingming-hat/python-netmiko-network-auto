from models.device import Device_model
import yaml
from services.connection_sevice import ConnectionService
#创建对象，类在connction
conn = ConnectionService()


if __name__ == "__main__":
    with open("device_list/devices.yaml","r",encoding="utf_8") as f:
        devices_config = yaml.safe_load(f)
        for device in devices_config["devices1"]:
            #把数据传给models.device.py的Device_model类，实例化对象，再传回来给device_data，传给connect1方法
            device_data = Device_model(**device)
            #连接conn.connect1(device_data1)
            conn.connect1(device_data)

            print(device_data.name,device_data.ip,device_data.username,device_data.password,device_data.device_type)