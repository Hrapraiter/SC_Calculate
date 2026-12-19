import sys
from PyQt6.QtWidgets import (QApplication ,QMainWindow , QLabel , QLineEdit , QPushButton , QGraphicsView , QGraphicsScene)
from PyQt6 import uic
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QMovie
import random
from utils.load_files import get_files_this_directory

gifs = get_files_this_directory("animation/")

class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        
        uic.loadUi("UI/appUI.ui" , self)
        
        self.setFixedSize(400 , 280);
        self.setWindowFlags(self.windowFlags() | Qt.WindowType.WindowStaysOnTopHint)
        self.windowTitle = "SC_Calculate.exe"
        self.price = 0;

        if not gifs is None and len(gifs) > 0:
            self.scene = QGraphicsScene()
            self.graphics_gif.setScene(self.scene)
        

            self.movie = QMovie(gifs[random.randint(0 , len(gifs)-1)])
            self.movie.setCacheMode(QMovie.CacheMode.CacheAll)
        
            self.label = QLabel()
            self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.label.setMovie(self.movie)
        
            self.proxy = self.scene.addWidget(self.label)
        
            self.resizeEvent = self.on_resize
            but = QPushButton()

            self.line_price.textChanged.connect(self.line_price_change)
            self.line_amount.textChanged.connect(self.line_amount_change)
            self.line_price.returnPressed.connect(self.focus_amount_line)
            self.line_amount.returnPressed.connect(self.button_click)
            
            self.button_calculate.pressed.connect(self.button_click)
            self.button_clr.pressed.connect(self.button_clr_click)
            
            self.movie.start()
            
    def focus_amount_line(self):
        self.line_amount.setFocus()
    
    def valid(self):
        amount = self.line_amount.text().replace(" " , "")
        price = self.line_price.text().replace(" " , "")
        if len(price): 
            self.price = float(price.replace('.','' ))
        if len(amount) and len(price):
            self.amount = float(amount.replace('.' , ''))
            #self.price = float(price.replace('.','' ))
            return True
        else:
            self.label_output_value.setText("Invalid")
            return False
    
    def line_price_change(self) :self.line_price.setText(str.join('' , filter(lambda x : True if x.isdigit() or x == ' ' or x == '.' else False, self.line_price.text())))
    def line_amount_change(self):self.line_amount.setText(str.join('' , filter(lambda x : True if x.isdigit() or x == ' ' or x == '.' else False, self.line_amount.text())))

    def button_clr_click(self):
        self.line_amount.setText("")
        self.line_price.setText("")
        self.label_output_value.setText("")
        self.label_output_value_2.setText("")

    def button_click(self):
        valid = self.valid()
        if valid and not valid is None:
            output = str(self.price / self.amount)
            self.label_output_value.setText(f"{self.line_output_this_float(output)} за шт.")

        output_1 = str(self.price * 0.95)
        if self.price > 0 :
            self.label_output_value_2.setText(f"{self.line_output_this_float(output_1)} (Чистые).")
    
    def line_output_this_float(self , output:str):
        
        intPart , floatPart = output.split('.',1)
        
        floatPart = floatPart[0:2]
        
        if len(intPart) > 3:
            formInt = self.format_output_value(intPart)
            return f"{formInt}.{floatPart}"
        else:
            return f"{intPart}.{floatPart}"    
        
            
    def format_output_value(self , output:str):
        if len(output)<=3:
            return output
        
        parts = []
        for i in range(len(output) , 0 , -3):
            start = max(0 ,i - 3)
            parts.append(output[start:i])
        
        return " ".join(parts[::-1])
    
    def on_resize(self , event):
        view_size = self.graphics_gif.size()
        if not self.movie.currentPixmap().isNull():
            pixmap_size = self.movie.currentPixmap().size()
            scale = min((view_size.width()*0.97) / pixmap_size.width(),
                        (view_size.height()*0.97) / pixmap_size.height())
            self.proxy.setScale(scale)
        
if __name__ == "__main__":
    
    app = QApplication(sys.argv)
    
    window = Window()
    window.show()
    
    sys.exit(app.exec())       