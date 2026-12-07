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

    def directory_browser(self):
        directory_location = QFileDialog.getExistingDirectory(self, "Select Directory Location")
        if directory_location:
            self.current_directory = directory_location
            self.dir_label.setText(f"Selected Directory: {directory_location}")

    def mk_parent_folder(self):
        if not self.current_directory:
            QMessageBox.warning(self, "Error", "Please select a directory location first.")
            return

        par_folder_name = self.par_folder_input.text().strip()
        if not par_folder_name:
            QMessageBox.warning(self, "Error", "Please enter a parent folder name and try again.")
            return

        folder_path = os.path.join(self.current_directory, par_folder_name)

        try:
            os.makedirs(folder_path, exist_ok=True)
            self.folders[folder_path] = {'name': par_folder_name, 'parent':None}
            self.mk_newtab(folder_path)
            QMessageBox.information(self, "Success", f"Folder created: {folder_path}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to make folder: {e}, please try again.")

    def mk_sub_folder(self):
        if not self.current_folder_selected:
            QMessageBox.warning(self, "Error", "Please select a parent folder below and try again.")
            return

        sub_folder_name = self.sub_folder_input.text().strip()
        if not sub_folder_name:
            QMessageBox.warning(self, "Error", "Please enter a subfolder name and try again.")
            return

        par_folder_path = self.current_folder_selected
        sub_folder_path = os.path.join(par_folder_path, sub_folder_name)

        try:
            os.makedirs(sub_folder_path, exist_ok=True)
            self.folders[sub_folder_path] = {'name': sub_folder_name, 'parent': par_folder_path}
            self.update_tabtree(par_folder_path)
            QMessageBox.information(self, "Success", f"Subfolder created: {sub_folder_path}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to create subfolder: {e}, please try again.")