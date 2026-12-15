- ############文档文件说明
- main.py:主文件，只负责 调用类或者函数的结果  



- devices.yaml:放设备清单列表，比如，有多少台放多少台
- device.py:放数据的初始化__init__
- connection_server.py:放与交换机连接的方法

- 数据流向理解——>
- main.py文件去读取device_list/devices.yaml文件，获取设备清单列表
- 然后把读取的列表清单，传给models/device.py进行魔法初始化，数据初始化后，传回原main.py文件，重新赋值给device_data
- 在main.py文件中创建对象引用services/connection_ser.py文件中的方法,也就是函数connect1 ==新增一个对象conn接收
- 然后调用conn.connect1(device_data)方法，传入初始化后的数据device_data，进行交换机连接操作
- 接住设备配置信息，机设备名称，传参给文件模块处理进行备份处理
- class BackupService 定义类，main 进行传参调用，同时把backup的return的结果给了backup_result
- backup_result = file.backup_device(device_data,backup_sevice_info)
-创建类的对象，并传参至report过去加工数据
- report_receive.report_a(device_data,backup_result)
- 
- 


