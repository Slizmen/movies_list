import sys

import sqlite3

from PyQt6.QtWidgets import QApplication, QWidget, QTableWidgetItem

from movies import Ui_Form

DATABASE_NAME = 'movies_db.db'

def connectDB():
    try:
        return sqlite3.connect(f'file:{DATABASE_NAME}?mode=rw', uri=True)
    except sqlite3.DatabaseError as e:
        print(e.__class__.__name__, ':', e, sep='')
        sys.exit(-1)

class Window(QWidget, Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.con = connectDB()
        self.showMovies()
        self.addButton.clicked.connect(self.addFilm)
        self.directorComboBox.addItems(['1.Роберт Земекис', '2.Джеймс Кэмерон', '3.Стивен Спилберг', '4.Кристофер Нолан', '5.Роджер Аллерс'])
        self.director_id = {'1.Роберт Земекис':1, '2.Джеймс Кэмерон':2, '3.Стивен Спилберг':3, '4.Кристофер Нолан':4, '5.Роджер Аллерс':5}
    def showMovies(self):
        result = self.con.execute('SELECT * FROM movies').fetchall()
        self.tableWidget.setRowCount(len(result))
        self.tableWidget.setColumnCount(len(result[0]))
        self.tableWidget.setHorizontalHeaderLabels(['ID', 'Название', 'Год', 'Длительность', 'ID режиссера'])
        for i, row in enumerate(result):
            for j, value in enumerate(row):
                self.tableWidget.setItem(i, j, QTableWidgetItem(str(value) if value else ' '))
        self.tableWidget.resizeColumnsToContents()
    
    def addFilm(self):
        self.con.execute('INSERT INTO movies (ID,  title, year, duration, ID director) VALUES (len(result)+1, self.titleEdit.text(), self.yearSpinBox.value(), self.durationSpinBox.value(), self.director_id[self.directorComboBox.currentText())]')
        self.con.commit()



app = QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec())