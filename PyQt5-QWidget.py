import sys
from PyQt5.QtWidgets import QApplication, QWidget,QMessageBox,QHBoxLayout,QPushButton
from PyQt5.QtGui import QIcon  


class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(200,200,400,400)
        self.setWindowTitle("Qwindow")
        self.setWindowIcon(QIcon('python.png'))
        
        hbox=QHBoxLayout()
        buton1=QPushButton("uyari")

        buton1.clicked.connect(self.uyari)
        buton2=QPushButton("bilgilendirme")

        buton2.clicked.connect(self.bilgilendirme)
        buton3=QPushButton("secim")

        buton3.clicked.connect(self.secim) 
        hbox.addWidget(buton1)
        hbox.addWidget(buton2)
        hbox.addWidget(buton3)    
        
        self.setLayout(hbox)         

    def uyari (self):
       QMessageBox.warning(self,"uyari","BU BİR UYARI MESAJIDIR")
      


    def bilgilendirme(self):
         QMessageBox.information(self,"bilgilendirme","bu bir bilgilendirme mesajıdır")
    def secim(self):    
  
       yanit= QMessageBox.question(self,"secim","bu bir secim metnidir",QMessageBox.Yes,QMessageBox.No)
       if yanit==QMessageBox.Yes:
           print("yes tiklandi")
       else:
           print("no tiklandi")




       



     



app=QApplication(sys.argv)  
window=Window()
window.show()
sys.exit(app.exec_())


                   