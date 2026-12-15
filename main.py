from models.device import Device_model
import yaml
from services.connection_sevice import ConnectionService

if __name__ == "__main__":
    with open("device_list/devices.yaml","r",encoding="utf_8") as f:
        devices_config = yaml.safe_load(f)
        for device in devices_config["devices"]:
            #把数据传给connection去加工
            device_data = Device_model(**device)



#调用connetion结果
conn = ConnectionService()
conn.connect(device_data)
