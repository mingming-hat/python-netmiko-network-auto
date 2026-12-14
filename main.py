from jioaben.backups_network import backups_device
import yaml

with open("device_list/devices.yaml","r",encoding="utf_8") as f:
    data = yaml.safe_load(f)
    device_list1 = data["devices"]

    for i in device_list1:
        backups_device(i)