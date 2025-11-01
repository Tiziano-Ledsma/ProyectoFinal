from PySide6.QtWidgets import QApplication, QMainWindow
from Main_window import Ui_MainWindow

import sys

app = QApplication(sys.argv)


main_window = QMainWindow()


ui = Ui_MainWindow()
ui.setupUi(main_window)


main_window.show()

sys.exit(app.exec())
