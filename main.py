from jioaben.backups_network import backups_device
import yaml
import csv
import os
from datetime import datetime

with open("device_list/devices.yaml","r",encoding="utf_8") as f:
    data = yaml.safe_load(f)
    device_list1 = data["devices"]

results = []
for i in device_list1:
    result = backups_device(i)
    if result is not None:
        results.append(result)

os.makedirs("report_list", exist_ok=True)
report_path = f"report_list/report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
with open(report_path,"w",newline="",encoding="utf-8") as f:
    filternames = ["设备名","ip地址","结果","备份文件路径","失败原因"]
    writer = csv.DictWriter(f,fieldnames=filternames)
    writer.writeheader()
    writer.writerows(results)