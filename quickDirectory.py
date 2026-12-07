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

    def create_ui(self):
        main_layout = QVBoxLayout()

        # Browser UI to select directory location on users computer
        dir_selection_lay = QHBoxLayout()
        self.dir_label = QLabel("Selected Directory: None")
        dir_browse_btn = QPushButton("Browse...")
        dir_browse_btn.clicked.connect(self.directory_browser)
        
        dir_selection_lay.addWidget(self.dir_label)
        dir_selection_lay.addWidget(dir_browse_btn)
        main_layout.addLayout(dir_selection_lay)

        # Parent Folder UI
        parent_folder_lay = QHBoxLayout()
        self.par_folder_input = QLineEdit()
        self.par_folder_input.setPlaceholderText("Enter a parent folder name...")
        parent_folder_btn = QPushButton("Create Parent Folder")
        parent_folder_btn.clicked.connect(self.mk_parent_folder)
        
        parent_folder_lay.addWidget(self.par_folder_input)
        parent_folder_lay.addWidget(parent_folder_btn)
        main_layout.addLayout(parent_folder_lay)

        # Subfolder UI
        sub_folder_lay = QHBoxLayout()
        self.sub_folder_input = QLineEdit()
        self.sub_folder_input.setPlaceholderText("Enter a subfolder name...")
        sub_folder_btn = QPushButton("Create Subfolder")
        sub_folder_btn.clicked.connect(self.mk_sub_folder)

        sub_folder_lay.addWidget(self.sub_folder_input)
        sub_folder_lay.addWidget(sub_folder_btn)
        main_layout.addLayout(sub_folder_lay)

        # Tabs to navigate thru the directory while creating parent folders and subfolders
        self.foldertabs = QTabWidget()
        self.foldertabs.setTabsClosable(True)
        self.foldertabs.tabCloseRequested.connect(self.close_tabs)
        main_layout.addWidget(self.foldertabs)

        self.setLayout(main_layout)