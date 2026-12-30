from bmswin import Ui_MainWindow
from user import User
from PyQt5.QtWidgets import QApplication,QMainWindow,QMessageBox

class BMSManager(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super(BMSManager,self).__init__()
        super().__init__()
        self.setupUi(self)
        self.pushButton_6.clicked.connect(self.click_search)
        self.pushButton_7.clicked.connect(self.click_borrow)
        self.pushButton_8.clicked.connect(self.click_return)
        self.pushButton_9.clicked.connect(self.click_modify)
    
    def click_search(self):
        self.stackedWidget.setCurrentIndex(0)
 
    def click_borrow(self):
        self.stackedWidget.setCurrentIndex(1)

    def click_return(self):
        self.stackedWidget.setCurrentIndex(2)
 
    def click_modify(self):
        self.stackedWidget.setCurrentIndex(3)
    
