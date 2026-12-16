from Tools.scripts.mkreal import mkrealfile
import csv
from models.device import Device_model
import yaml
import os

from services import backup_sevice
from services.connection_sevice import ConnectionService
from services.backup_sevice import BackupService
from services.report_service import Report
#创建对象，类在connction
#加工数据类
conn = ConnectionService()
#文件备份调用类
file = BackupService()
#存取备份报告类
report_receive = Report()



if __name__ == "__main__":
    #这个是是读取yaml文件，不用替换成csv读取
    # with open("device_list/devices.yaml","r",encoding="utf_8") as f:
    #     devices_config = yaml.safe_load(f)
    #     for device in devices_config["devices1"]:
    #调整成vsv文件读取模式
    with open("device_list/devices.csv","r",encoding="utf-8-sig",newline="") as f:
        devices_config = csv.DictReader(f)
        for device in devices_config:
            #把数据传给models.device.py的Device_model类，实例化对象，再传回来给device_data，传给connect1方法
            device_data = Device_model(**device)
            #连接conn.connect1(device_data1),把结果保存到backup_service_info
            backup_sevice_info = conn.connect1(device_data)
            # file.backup_device(device_data,backup_sevice_info)
            #接收backup_service的返回值,传参给
            backup_result = file.backup_device(device_data,backup_sevice_info)
            #调用对象并传参过去report_service.py
            report_receive.report_a(device_data,backup_result)

        print(device_data.name,device_data.ip,device_data.device_type)