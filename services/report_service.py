import os
import csv
from datetime import datetime


class Report():
    def report_a(self,device_data,report_result):
        try:
            os.makedirs("report_list",exist_ok=True)
            now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            report_path = f"report_list/{device_data.name}_{now}.csv"
            #定义表头列名的字段
            file_table = ["name","ip","status","file","error"]
            with open(report_path,"w",newline="",encoding="utf-8") as f:
                writer = csv.DictWriter(f,fieldnames=file_table)
                writer.writeheader()
                writer.writerow(report_result)
            print(f"{device_data.name}:设备日志信息已成功备份,路径是:{report_path}")
        except Exception as e:
            print(f"{device_data.name}日志备份失败,{e}")
        finally:
            f.close()


