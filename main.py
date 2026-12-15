from models.device import Device_model
import yaml

from services import backup_sevice
from services.connection_sevice import ConnectionService
from services.backup_sevice import BackupService
#创建对象，类在connction
conn = ConnectionService()
file = BackupService()

if __name__ == "__main__":
    with open("device_list/devices.yaml","r",encoding="utf_8") as f:
        devices_config = yaml.safe_load(f)
        for device in devices_config["devices1"]:
            #把数据传给models.device.py的Device_model类，实例化对象，再传回来给device_data，传给connect1方法
            device_data = Device_model(**device)
            #连接conn.connect1(device_data1)
            backup_sevice_info = conn.connect1(device_data)
            file.backup_device(device_data,backup_sevice_info)

            print(device_data.name,device_data.ip,device_data.device_type)