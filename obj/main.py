from mywin import Ui_MainWindow
from bms import BMSManager
from user import User
from PyQt5.QtWidgets import QApplication,QMainWindow,QMessageBox
import sys
from PyQt5 import QtCore
QtCore.QCoreApplication.setAttribute(QtCore.Qt.AA_EnableHighDpiScaling)


class LoginManager(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super(LoginManager,self).__init__()
        super().__init__()
        self.setupUi(self)
        self.pushButton.clicked.connect(self.click_register)
        self.pushButton_2.clicked.connect(self.click_login)
        self.pushButton_3.clicked.connect(self.user_login)
        self.pushButton_4.clicked.connect(self.user_register)
        

    def click_register(self):
        self.stackedWidget.setCurrentIndex(1)
 
    def click_login(self):
        self.stackedWidget.setCurrentIndex(0)
    
    def user_login(self):
        username = self.lineEdit.text()
        password = self.lineEdit_2.text()
        if (username is None) or (password is None):
            QMessageBox.warning(None,"错误", "用户名或密码为空",QMessageBox.Close)
        else:
            now_user = User(username,password)
            if(now_user.login()):
                # QMessageBox.information(None,"提示","登录成功",QMessageBox.Close)
                self.hide()
                self.bms_win = BMSManager()
                self.bms_win.show()
            else:
                QMessageBox.warning(None,"错误","用户名或密码错误",QMessageBox.Close)
    
    def user_register(self):
        username = self.lineEdit_3.text()
        password1 = self.lineEdit_4.text()
        password2 = self.lineEdit_5.text()
        if (username is None) or (password1 is None) or (password2 is None):
            QMessageBox.warning(None,"错误","用户名或密码为空",QMessageBox.Close)
        elif password2!=password1:
            QMessageBox.warning(None,"错误","两次输入的密码不一致！请重新输入",QMessageBox.Close)
        else:
            now_user = User(username,password1)
            now_user.register()
            QMessageBox.information(None,"提示","注册成功，请登录！",QMessageBox.Close)
            self.click_login()


    

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ex = LoginManager()
    ex.show()
    sys.exit(app.exec_())
