from multiprocessing import connection
from models import device
from services.connection_sevice import ConnectionService
from datetime import datetime
import os

class BackupService():
    def backup_device(self, device_data,backup_service_info):
        try:
            #加入设备掉线，跳过空备份的逻辑
            if backup_service_info is None:
                return {
                    "name": device_data.name,
                    "ip":device_data.ip,
                    "status":"失败",
                    "file": "",
                    "error":"设备未连接，未获取到配置，未备份"

                }
            now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            backup_file_path = f"{now}--{device_data.name}--config.txt"
            if not os.path.exists("backup"):
                os.makedirs("backup")
            with open(f"backup/{backup_file_path}", "w", encoding="utf_8") as f:
                f.write(backup_service_info)
                print(f"{device_data.name}备份成功")
            return {
                "name": device_data.name,
                "ip": device_data.ip,
                "status": "成功",
                "file": backup_file_path,
                "error": ""

            }
        except Exception as e:
            print(f"{device_data.name}备份失败，请检查:,{e}")
            return {
                "name": device_data.name,
                "ip": device_data.ip,
                "status": "失败",
                "file": "",
                "error": f"{e}"

        }