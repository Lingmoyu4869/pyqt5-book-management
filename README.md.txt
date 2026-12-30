# PyQt5 图书管理系统
技术栈：Python + PyQt5

## 功能
图书录入、查询、修改、删除；登录界面等基础管理功能。

##介绍：此界面使用的是自行设计的ui界面，使用代码进行连接，如果需要更改页面布置需要qt相关软件，并在代码链接部分进行修改。界面文件开头如
        self.pushButton.clicked.connect(self.click_register)
        self.pushButton_2.clicked.connect(self.click_login)
        self.pushButton_3.clicked.connect(self.user_login)
        self.pushButton_4.clicked.connect(self.user_register)
        这种格式的链接代码，其中pushButton后面的数字是控件编号，如果更改请在qt里面自行注意。
	文件后缀名ui即为两个界面
## 注意事项 & 现存问题
首次运行前需要手动新建一个空的 obj/files/users.txt，否则登录/注册会报文件不存在的错。
## 运行方式
1. 安装依赖：pip install pyqt5
2. 运行主程序：python main.py