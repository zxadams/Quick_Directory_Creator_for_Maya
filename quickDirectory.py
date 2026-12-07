import os
import maya.cmds as cmds
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton,
    QTabWidget, QWidget, QMessageBox, QFileDialog, QLabel, QTreeWidget, QTreeWidgetItem
)
from PySide6.QtCore import Qt
from shiboken6 import wrapInstance
import maya.OpenMayaUI as omui

def maya_window():
    ptr = omui.MQtUtil.mainWindow()
    return wrapInstance(int(ptr), QDialog)

class DirectoryUI(QDialog):
    def __init__(self, parent = maya_window()):
        super(DirectoryUI, self).__init__(parent)
        self.setWindowTitle("Quick Maya Directory")
        self.setMinimumWidth(600)

        self.folders = {}
        self.current_directory = None
        self.tab_branches = {}
        self.current_folder_selected = None
        self.create_ui()

    