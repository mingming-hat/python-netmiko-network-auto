from multiprocessing import connection

from models import device
from services.connection_sevice import ConnectionService
from datetime import datetime
import os

class BackupService(ConnectionService):
    def backup_device(self, device_data,backup_service_info):
        try:
            now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            backup_file_path = f"{now}--{device_data.name}--config.txt"
            if not os.path.exists("backup"):
                os.makedirs("backup")
            with open(f"backup/{backup_file_path}", "w", encoding="utf_8") as f:
                f.write(backup_service_info)
                print(f"{device_data.name}备份成功")
        except Exception as e:
            print(f"{device_data.name}备份失败，请检查:,{e}")