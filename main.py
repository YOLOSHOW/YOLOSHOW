import logging
import os
import sys

# Keep generated UI support modules importable before window modules are imported.
sys.path.append(os.path.join(os.getcwd(), "ui"))

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

from utils import glo
from yoloshow.ChangeWindow import yoloshow2vs, vs2yoloshow
from yoloshow.Window import YOLOSHOWVSWindow as yoloshowVSWindow
from yoloshow.Window import YOLOSHOWWindow as yoloshowWindow


def main() -> int:
    sys.stdout = open(os.devnull, "w")
    logging.disable(logging.CRITICAL)

    app = QApplication([])
    app.setWindowIcon(QIcon("images/yoloshow.ico"))
    app.setStyleSheet("QFrame { border: none; }")

    yoloshow = yoloshowWindow()
    yoloshowvs = yoloshowVSWindow()

    glo._init()
    glo.set_value("yoloshow", yoloshow)
    glo.set_value("yoloshowvs", yoloshowvs)

    yoloshow_glo = glo.get_value("yoloshow")
    yoloshowvs_glo = glo.get_value("yoloshowvs")

    yoloshow_glo.show()
    yoloshow_glo.ui.src_vsmode.clicked.connect(yoloshow2vs)
    yoloshowvs_glo.ui.src_singlemode.clicked.connect(vs2yoloshow)

    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
