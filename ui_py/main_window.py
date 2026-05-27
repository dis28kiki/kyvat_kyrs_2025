# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QDateEdit,
    QGroupBox, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QMainWindow, QPushButton, QSizePolicy,
    QSpacerItem, QStatusBar, QTabWidget, QTableWidget,
    QTableWidgetItem, QTextEdit, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1100, 700)
        MainWindow.setMinimumSize(QSize(900, 600))
        MainWindow.setStyleSheet(u"QMainWindow {\n"
"    background-color: #f0f4f8;\n"
"   }\n"
"\n"
"   QLineEdit {\n"
"    padding: 10px 14px;\n"
"    border: 1px solid #cbd5e1;\n"
"    border-radius: 8px;\n"
"    background-color: white;\n"
"    font-size: 13px;\n"
"    color: #1e293b;\n"
"   }\n"
"\n"
"   QLineEdit:focus {\n"
"    border-color: #3b82f6;\n"
"    background-color: #f8fafc;\n"
"   }\n"
"\n"
"   QLineEdit::placeholder {\n"
"    color: #94a3b8;\n"
"   }\n"
"\n"
"   QPushButton {\n"
"    padding: 10px 18px;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    font-size: 13px;\n"
"    font-weight: 500;\n"
"    color: white;\n"
"   }\n"
"\n"
"   /* \u041a\u043d\u043e\u043f\u043a\u0438 \u041d\u0430\u0439\u0442\u0438 */\n"
"   QPushButton#studentSearchBtn,\n"
"   QPushButton#teacherSearchBtn,\n"
"   QPushButton#groupSearchBtn {\n"
"    background-color: #3b82f6;\n"
"   }\n"
"\n"
"   QPushButton#studentSearchBtn:hover,\n"
"   QPushButton#teacherSearchBtn:hover,\n"
"   QPushButton#groupSearchBtn:hover {\n"
"    background-color: #"
                        "2563eb;\n"
"   }\n"
"\n"
"   /* \u041a\u043d\u043e\u043f\u043a\u0438 \u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c */\n"
"   QPushButton#studentAddBtn,\n"
"   QPushButton#teacherAddBtn,\n"
"   QPushButton#groupAddBtn {\n"
"    background-color: #10b981;\n"
"    padding: 10px 22px;\n"
"   }\n"
"\n"
"   QPushButton#studentAddBtn:hover,\n"
"   QPushButton#teacherAddBtn:hover,\n"
"   QPushButton#groupAddBtn:hover {\n"
"    background-color: #059669;\n"
"   }\n"
"\n"
"   /* \u041a\u043d\u043e\u043f\u043a\u0438 \u0417\u0430\u0433\u0440\u0443\u0437\u0438\u0442\u044c */\n"
"   QPushButton#loadJournalBtn,\n"
"   QPushButton#loadAttBtn {\n"
"    background-color: #3b82f6;\n"
"   }\n"
"\n"
"   QPushButton#loadJournalBtn:hover,\n"
"   QPushButton#loadAttBtn:hover {\n"
"    background-color: #2563eb;\n"
"   }\n"
"\n"
"   /* \u041a\u043d\u043e\u043f\u043a\u0438 \u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c */\n"
"   QPushButton#saveJournalBtn,\n"
"   QPushButton#saveAttBtn {\n"
"    background-color: #10b981;\n"
""
                        "    padding: 10px 26px;\n"
"   }\n"
"\n"
"   QPushButton#saveJournalBtn:hover,\n"
"   QPushButton#saveAttBtn:hover {\n"
"    background-color: #059669;\n"
"   }\n"
"\n"
"   QPushButton#reportBtn {\n"
"    background-color: #3b82f6;\n"
"    padding: 12px 32px;\n"
"    font-size: 14px;\n"
"   }\n"
"\n"
"   QPushButton#reportBtn:hover {\n"
"    background-color: #2563eb;\n"
"   }\n"
"\n"
"   /* \u041a\u043d\u043e\u043f\u043a\u0438 \u0434\u0435\u0439\u0441\u0442\u0432\u0438\u0439 */\n"
"   QPushButton#editBtn1, QPushButton#editBtn2, QPushButton#editBtn3 {\n"
"    background-color: white;\n"
"    color: #3b82f6;\n"
"    border: 1px solid #93c5fd;\n"
"    padding: 10px 18px;\n"
"   }\n"
"\n"
"   QPushButton#editBtn1:hover, QPushButton#editBtn2:hover, QPushButton#editBtn3:hover {\n"
"    background-color: #eff6ff;\n"
"    border-color: #3b82f6;\n"
"   }\n"
"\n"
"   QPushButton#deleteBtn1, QPushButton#deleteBtn2, QPushButton#deleteBtn3 {\n"
"    background-color: white;\n"
"    color: #ef4444;\n"
"    border: 1px soli"
                        "d #fca5a5;\n"
"    padding: 10px 18px;\n"
"   }\n"
"\n"
"   QPushButton#deleteBtn1:hover, QPushButton#deleteBtn2:hover, QPushButton#deleteBtn3:hover {\n"
"    background-color: #fef2f2;\n"
"    border-color: #ef4444;\n"
"   }\n"
"\n"
"   QComboBox {\n"
"    padding: 10px 14px;\n"
"    border: 1px solid #cbd5e1;\n"
"    border-radius: 8px;\n"
"    background-color: white;\n"
"    font-size: 13px;\n"
"    color: #1e293b;\n"
"   }\n"
"\n"
"   QComboBox:focus {\n"
"    border-color: #3b82f6;\n"
"   }\n"
"\n"
"   QComboBox::drop-down {\n"
"    border: none;\n"
"    padding-right: 12px;\n"
"   }\n"
"\n"
"   QComboBox QAbstractItemView {\n"
"    background-color: white;\n"
"    border: 1px solid #e2e8f0;\n"
"    selection-background-color: #dbeafe;\n"
"    selection-color: #1e40af;\n"
"    border-radius: 6px;\n"
"    padding: 6px;\n"
"    outline: none;\n"
"   }\n"
"\n"
"   QDateEdit {\n"
"    padding: 10px 14px;\n"
"    border: 1px solid #cbd5e1;\n"
"    border-radius: 8px;\n"
"    background-color: white;\n"
"    f"
                        "ont-size: 13px;\n"
"    color: #1e293b;\n"
"   }\n"
"\n"
"   QDateEdit:focus {\n"
"    border-color: #3b82f6;\n"
"   }\n"
"\n"
"   QTabWidget::pane {\n"
"    border: none;\n"
"    background-color: white;\n"
"    border-radius: 12px;\n"
"   }\n"
"\n"
"   QTabBar::tab {\n"
"    background-color: transparent;\n"
"    color: #64748b;\n"
"    padding: 12px 24px;\n"
"    border: none;\n"
"    border-bottom: 2px solid transparent;\n"
"    font-size: 13px;\n"
"    font-weight: 500;\n"
"   }\n"
"\n"
"   QTabBar::tab:selected {\n"
"    color: #3b82f6;\n"
"    border-bottom: 2px solid #3b82f6;\n"
"    font-weight: 600;\n"
"   }\n"
"\n"
"   QTabBar::tab:hover {\n"
"    color: #1e293b;\n"
"    background-color: #f8fafc;\n"
"    border-radius: 8px 8px 0 0;\n"
"   }\n"
"\n"
"   QTableWidget {\n"
"    background-color: white;\n"
"    border: none;\n"
"    gridline-color: transparent;\n"
"    font-size: 13px;\n"
"    outline: none;\n"
"   }\n"
"\n"
"   QTableWidget::frame {\n"
"    border: none;\n"
"   }\n"
"\n"
"   QTableWid"
                        "get::item {\n"
"    padding: 10px 14px;\n"
"    border-bottom: 1px solid #e8f0fe;\n"
"    color: #334155;\n"
"    background-color: white;\n"
"    outline: none;\n"
"   }\n"
"\n"
"   QTableWidget::item:selected {\n"
"    background-color: #dbeafe;\n"
"    color: #1e40af;\n"
"   }\n"
"\n"
"   QTableWidget::item:hover {\n"
"    background-color: #f0f7ff;\n"
"   }\n"
"\n"
"   QTableWidget::item:alternate {\n"
"    background-color: #fafcff;\n"
"   }\n"
"\n"
"   QHeaderView::section {\n"
"    background-color: #eff6ff;\n"
"    color: #2563eb;\n"
"    padding: 12px 14px;\n"
"    border: none;\n"
"    border-bottom: 2px solid #bfdbfe;\n"
"    font-weight: 600;\n"
"    font-size: 12px;\n"
"   }\n"
"\n"
"   QHeaderView::section:vertical {\n"
"    background-color: #f8fafc;\n"
"    color: #94a3b8;\n"
"    padding: 8px 6px;\n"
"    border: none;\n"
"    border-right: 1px solid #e2e8f0;\n"
"    border-bottom: 1px solid #e8f0fe;\n"
"    font-size: 11px;\n"
"    min-width: 40px;\n"
"   }\n"
"\n"
"   QScrollBar:vertical {\n"
""
                        "    background-color: #f8fafc;\n"
"    width: 8px;\n"
"    border: none;\n"
"    border-radius: 4px;\n"
"   }\n"
"\n"
"   QScrollBar::handle:vertical {\n"
"    background-color: #cbd5e1;\n"
"    border-radius: 4px;\n"
"    min-height: 30px;\n"
"   }\n"
"\n"
"   QScrollBar::handle:vertical:hover {\n"
"    background-color: #94a3b8;\n"
"   }\n"
"\n"
"   QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {\n"
"    height: 0px;\n"
"   }\n"
"\n"
"   QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {\n"
"    background: none;\n"
"   }\n"
"\n"
"   QScrollBar:horizontal {\n"
"    background-color: #f8fafc;\n"
"    height: 8px;\n"
"    border: none;\n"
"    border-radius: 4px;\n"
"   }\n"
"\n"
"   QScrollBar::handle:horizontal {\n"
"    background-color: #cbd5e1;\n"
"    border-radius: 4px;\n"
"    min-width: 30px;\n"
"   }\n"
"\n"
"   QScrollBar::handle:horizontal:hover {\n"
"    background-color: #94a3b8;\n"
"   }\n"
"\n"
"   QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {\n"
""
                        "    width: 0px;\n"
"   }\n"
"\n"
"   QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"   }\n"
"\n"
"   QAbstractScrollArea::corner {\n"
"    background-color: #f8fafc;\n"
"    border: none;\n"
"   }\n"
"\n"
"   QTextEdit {\n"
"    border: 1px solid #cbd5e1;\n"
"    border-radius: 8px;\n"
"    background-color: white;\n"
"    font-size: 13px;\n"
"    color: #1e293b;\n"
"    padding: 12px;\n"
"   }\n"
"\n"
"   QLabel {\n"
"    color: #334155;\n"
"    font-size: 13px;\n"
"    font-weight: 500;\n"
"   }\n"
"\n"
"   QGroupBox {\n"
"    border: 1px solid #e2e8f0;\n"
"    border-radius: 12px;\n"
"    margin-top: 12px;\n"
"    padding-top: 18px;\n"
"    font-weight: 600;\n"
"    color: #1e293b;\n"
"    background-color: white;\n"
"   }\n"
"\n"
"   QGroupBox::title {\n"
"    subcontrol-origin: margin;\n"
"    left: 18px;\n"
"    padding: 0 8px;\n"
"    color: #3b82f6;\n"
"   }\n"
"\n"
"   QStatusBar {\n"
"    background-color: #1e293b;\n"
"    color: #f1f5f9;\n"
"    font"
                        "-size: 12px;\n"
"    padding: 6px 14px;\n"
"   }\n"
"   ")
        self.centralWidget = QWidget(MainWindow)
        self.centralWidget.setObjectName(u"centralWidget")
        self.mainLayout = QVBoxLayout(self.centralWidget)
        self.mainLayout.setSpacing(0)
        self.mainLayout.setObjectName(u"mainLayout")
        self.mainLayout.setContentsMargins(10, 10, 10, 10)
        self.mainTabs = QTabWidget(self.centralWidget)
        self.mainTabs.setObjectName(u"mainTabs")
        self.studentsTab = QWidget()
        self.studentsTab.setObjectName(u"studentsTab")
        self.studentsLayout = QVBoxLayout(self.studentsTab)
        self.studentsLayout.setSpacing(10)
        self.studentsLayout.setObjectName(u"studentsLayout")
        self.studentsLayout.setContentsMargins(18, 18, 18, 18)
        self.studentsTop = QHBoxLayout()
        self.studentsTop.setSpacing(12)
        self.studentsTop.setObjectName(u"studentsTop")
        self.studentSearch = QLineEdit(self.studentsTab)
        self.studentSearch.setObjectName(u"studentSearch")
        self.studentSearch.setMinimumSize(QSize(320, 38))

        self.studentsTop.addWidget(self.studentSearch)

        self.studentSearchBtn = QPushButton(self.studentsTab)
        self.studentSearchBtn.setObjectName(u"studentSearchBtn")
        self.studentSearchBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.studentsTop.addWidget(self.studentSearchBtn)

        self.studentSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.studentsTop.addItem(self.studentSpacer)

        self.studentAddBtn = QPushButton(self.studentsTab)
        self.studentAddBtn.setObjectName(u"studentAddBtn")
        self.studentAddBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.studentsTop.addWidget(self.studentAddBtn)


        self.studentsLayout.addLayout(self.studentsTop)

        self.studentsTable = QTableWidget(self.studentsTab)
        if (self.studentsTable.columnCount() < 7):
            self.studentsTable.setColumnCount(7)
        __qtablewidgetitem = QTableWidgetItem()
        self.studentsTable.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.studentsTable.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.studentsTable.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.studentsTable.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.studentsTable.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.studentsTable.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.studentsTable.setHorizontalHeaderItem(6, __qtablewidgetitem6)
        self.studentsTable.setObjectName(u"studentsTable")
        self.studentsTable.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.studentsTable.setAlternatingRowColors(True)
        self.studentsTable.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.studentsTable.setShowGrid(False)
        self.studentsTable.setColumnCount(7)

        self.studentsLayout.addWidget(self.studentsTable)

        self.studentsButtons = QHBoxLayout()
        self.studentsButtons.setSpacing(12)
        self.studentsButtons.setObjectName(u"studentsButtons")
        self.studentBtnSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.studentsButtons.addItem(self.studentBtnSpacer)

        self.editBtn1 = QPushButton(self.studentsTab)
        self.editBtn1.setObjectName(u"editBtn1")
        self.editBtn1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.studentsButtons.addWidget(self.editBtn1)

        self.deleteBtn1 = QPushButton(self.studentsTab)
        self.deleteBtn1.setObjectName(u"deleteBtn1")
        self.deleteBtn1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.studentsButtons.addWidget(self.deleteBtn1)


        self.studentsLayout.addLayout(self.studentsButtons)

        self.mainTabs.addTab(self.studentsTab, "")
        self.teachersTab = QWidget()
        self.teachersTab.setObjectName(u"teachersTab")
        self.teachersLayout = QVBoxLayout(self.teachersTab)
        self.teachersLayout.setSpacing(10)
        self.teachersLayout.setObjectName(u"teachersLayout")
        self.teachersLayout.setContentsMargins(18, 18, 18, 18)
        self.teachersTop = QHBoxLayout()
        self.teachersTop.setSpacing(12)
        self.teachersTop.setObjectName(u"teachersTop")
        self.teacherSearch = QLineEdit(self.teachersTab)
        self.teacherSearch.setObjectName(u"teacherSearch")
        self.teacherSearch.setMinimumSize(QSize(320, 38))

        self.teachersTop.addWidget(self.teacherSearch)

        self.teacherSearchBtn = QPushButton(self.teachersTab)
        self.teacherSearchBtn.setObjectName(u"teacherSearchBtn")
        self.teacherSearchBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.teachersTop.addWidget(self.teacherSearchBtn)

        self.teacherSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.teachersTop.addItem(self.teacherSpacer)

        self.teacherAddBtn = QPushButton(self.teachersTab)
        self.teacherAddBtn.setObjectName(u"teacherAddBtn")
        self.teacherAddBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.teachersTop.addWidget(self.teacherAddBtn)


        self.teachersLayout.addLayout(self.teachersTop)

        self.teachersTable = QTableWidget(self.teachersTab)
        if (self.teachersTable.columnCount() < 5):
            self.teachersTable.setColumnCount(5)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.teachersTable.setHorizontalHeaderItem(0, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.teachersTable.setHorizontalHeaderItem(1, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.teachersTable.setHorizontalHeaderItem(2, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.teachersTable.setHorizontalHeaderItem(3, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.teachersTable.setHorizontalHeaderItem(4, __qtablewidgetitem11)
        self.teachersTable.setObjectName(u"teachersTable")
        self.teachersTable.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.teachersTable.setAlternatingRowColors(True)
        self.teachersTable.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.teachersTable.setShowGrid(False)
        self.teachersTable.setColumnCount(5)

        self.teachersLayout.addWidget(self.teachersTable)

        self.teachersButtons = QHBoxLayout()
        self.teachersButtons.setSpacing(12)
        self.teachersButtons.setObjectName(u"teachersButtons")
        self.teacherBtnSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.teachersButtons.addItem(self.teacherBtnSpacer)

        self.editBtn2 = QPushButton(self.teachersTab)
        self.editBtn2.setObjectName(u"editBtn2")
        self.editBtn2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.teachersButtons.addWidget(self.editBtn2)

        self.deleteBtn2 = QPushButton(self.teachersTab)
        self.deleteBtn2.setObjectName(u"deleteBtn2")
        self.deleteBtn2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.teachersButtons.addWidget(self.deleteBtn2)


        self.teachersLayout.addLayout(self.teachersButtons)

        self.mainTabs.addTab(self.teachersTab, "")
        self.groupsTab = QWidget()
        self.groupsTab.setObjectName(u"groupsTab")
        self.groupsLayout = QVBoxLayout(self.groupsTab)
        self.groupsLayout.setSpacing(10)
        self.groupsLayout.setObjectName(u"groupsLayout")
        self.groupsLayout.setContentsMargins(18, 18, 18, 18)
        self.groupsTop = QHBoxLayout()
        self.groupsTop.setSpacing(12)
        self.groupsTop.setObjectName(u"groupsTop")
        self.groupSearch = QLineEdit(self.groupsTab)
        self.groupSearch.setObjectName(u"groupSearch")
        self.groupSearch.setMinimumSize(QSize(320, 38))

        self.groupsTop.addWidget(self.groupSearch)

        self.groupSearchBtn = QPushButton(self.groupsTab)
        self.groupSearchBtn.setObjectName(u"groupSearchBtn")
        self.groupSearchBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.groupsTop.addWidget(self.groupSearchBtn)

        self.groupSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.groupsTop.addItem(self.groupSpacer)

        self.groupAddBtn = QPushButton(self.groupsTab)
        self.groupAddBtn.setObjectName(u"groupAddBtn")
        self.groupAddBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.groupsTop.addWidget(self.groupAddBtn)


        self.groupsLayout.addLayout(self.groupsTop)

        self.groupsTable = QTableWidget(self.groupsTab)
        if (self.groupsTable.columnCount() < 5):
            self.groupsTable.setColumnCount(5)
        __qtablewidgetitem12 = QTableWidgetItem()
        self.groupsTable.setHorizontalHeaderItem(0, __qtablewidgetitem12)
        __qtablewidgetitem13 = QTableWidgetItem()
        self.groupsTable.setHorizontalHeaderItem(1, __qtablewidgetitem13)
        __qtablewidgetitem14 = QTableWidgetItem()
        self.groupsTable.setHorizontalHeaderItem(2, __qtablewidgetitem14)
        __qtablewidgetitem15 = QTableWidgetItem()
        self.groupsTable.setHorizontalHeaderItem(3, __qtablewidgetitem15)
        __qtablewidgetitem16 = QTableWidgetItem()
        self.groupsTable.setHorizontalHeaderItem(4, __qtablewidgetitem16)
        self.groupsTable.setObjectName(u"groupsTable")
        self.groupsTable.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.groupsTable.setAlternatingRowColors(True)
        self.groupsTable.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.groupsTable.setShowGrid(False)
        self.groupsTable.setColumnCount(5)

        self.groupsLayout.addWidget(self.groupsTable)

        self.groupsButtons = QHBoxLayout()
        self.groupsButtons.setSpacing(12)
        self.groupsButtons.setObjectName(u"groupsButtons")
        self.groupBtnSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.groupsButtons.addItem(self.groupBtnSpacer)

        self.editBtn3 = QPushButton(self.groupsTab)
        self.editBtn3.setObjectName(u"editBtn3")
        self.editBtn3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.groupsButtons.addWidget(self.editBtn3)

        self.deleteBtn3 = QPushButton(self.groupsTab)
        self.deleteBtn3.setObjectName(u"deleteBtn3")
        self.deleteBtn3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.groupsButtons.addWidget(self.deleteBtn3)


        self.groupsLayout.addLayout(self.groupsButtons)

        self.mainTabs.addTab(self.groupsTab, "")
        self.journalTab = QWidget()
        self.journalTab.setObjectName(u"journalTab")
        self.journalLayout = QVBoxLayout(self.journalTab)
        self.journalLayout.setSpacing(10)
        self.journalLayout.setObjectName(u"journalLayout")
        self.journalLayout.setContentsMargins(18, 18, 18, 18)
        self.journalFilters = QHBoxLayout()
        self.journalFilters.setSpacing(12)
        self.journalFilters.setObjectName(u"journalFilters")
        self.journalGroupLabel = QLabel(self.journalTab)
        self.journalGroupLabel.setObjectName(u"journalGroupLabel")

        self.journalFilters.addWidget(self.journalGroupLabel)

        self.journalGroupBox = QComboBox(self.journalTab)
        self.journalGroupBox.setObjectName(u"journalGroupBox")
        self.journalGroupBox.setMinimumSize(QSize(160, 0))

        self.journalFilters.addWidget(self.journalGroupBox)

        self.journalDisciplineLabel = QLabel(self.journalTab)
        self.journalDisciplineLabel.setObjectName(u"journalDisciplineLabel")

        self.journalFilters.addWidget(self.journalDisciplineLabel)

        self.journalDisciplineBox = QComboBox(self.journalTab)
        self.journalDisciplineBox.setObjectName(u"journalDisciplineBox")
        self.journalDisciplineBox.setMinimumSize(QSize(160, 0))

        self.journalFilters.addWidget(self.journalDisciplineBox)

        self.journalDateFromLabel = QLabel(self.journalTab)
        self.journalDateFromLabel.setObjectName(u"journalDateFromLabel")

        self.journalFilters.addWidget(self.journalDateFromLabel)

        self.journalDateFrom = QDateEdit(self.journalTab)
        self.journalDateFrom.setObjectName(u"journalDateFrom")

        self.journalFilters.addWidget(self.journalDateFrom)

        self.journalDateToLabel = QLabel(self.journalTab)
        self.journalDateToLabel.setObjectName(u"journalDateToLabel")

        self.journalFilters.addWidget(self.journalDateToLabel)

        self.journalDateTo = QDateEdit(self.journalTab)
        self.journalDateTo.setObjectName(u"journalDateTo")

        self.journalFilters.addWidget(self.journalDateTo)

        self.loadJournalBtn = QPushButton(self.journalTab)
        self.loadJournalBtn.setObjectName(u"loadJournalBtn")
        self.loadJournalBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.journalFilters.addWidget(self.loadJournalBtn)

        self.journalFilterSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.journalFilters.addItem(self.journalFilterSpacer)


        self.journalLayout.addLayout(self.journalFilters)

        self.journalTable = QTableWidget(self.journalTab)
        self.journalTable.setObjectName(u"journalTable")
        self.journalTable.setShowGrid(False)

        self.journalLayout.addWidget(self.journalTable)

        self.journalBottomButtons = QHBoxLayout()
        self.journalBottomButtons.setSpacing(12)
        self.journalBottomButtons.setObjectName(u"journalBottomButtons")
        self.journalBtnSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.journalBottomButtons.addItem(self.journalBtnSpacer)

        self.saveJournalBtn = QPushButton(self.journalTab)
        self.saveJournalBtn.setObjectName(u"saveJournalBtn")
        self.saveJournalBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.journalBottomButtons.addWidget(self.saveJournalBtn)


        self.journalLayout.addLayout(self.journalBottomButtons)

        self.mainTabs.addTab(self.journalTab, "")
        self.attendanceTab = QWidget()
        self.attendanceTab.setObjectName(u"attendanceTab")
        self.attendanceLayout = QVBoxLayout(self.attendanceTab)
        self.attendanceLayout.setSpacing(10)
        self.attendanceLayout.setObjectName(u"attendanceLayout")
        self.attendanceLayout.setContentsMargins(18, 18, 18, 18)
        self.attendanceFilters = QHBoxLayout()
        self.attendanceFilters.setSpacing(12)
        self.attendanceFilters.setObjectName(u"attendanceFilters")
        self.attGroupLabel = QLabel(self.attendanceTab)
        self.attGroupLabel.setObjectName(u"attGroupLabel")

        self.attendanceFilters.addWidget(self.attGroupLabel)

        self.attGroupBox = QComboBox(self.attendanceTab)
        self.attGroupBox.setObjectName(u"attGroupBox")
        self.attGroupBox.setMinimumSize(QSize(160, 0))

        self.attendanceFilters.addWidget(self.attGroupBox)

        self.attDisciplineLabel = QLabel(self.attendanceTab)
        self.attDisciplineLabel.setObjectName(u"attDisciplineLabel")

        self.attendanceFilters.addWidget(self.attDisciplineLabel)

        self.attDisciplineBox = QComboBox(self.attendanceTab)
        self.attDisciplineBox.setObjectName(u"attDisciplineBox")
        self.attDisciplineBox.setMinimumSize(QSize(160, 0))

        self.attendanceFilters.addWidget(self.attDisciplineBox)

        self.attDateLabel = QLabel(self.attendanceTab)
        self.attDateLabel.setObjectName(u"attDateLabel")

        self.attendanceFilters.addWidget(self.attDateLabel)

        self.attDate = QDateEdit(self.attendanceTab)
        self.attDate.setObjectName(u"attDate")

        self.attendanceFilters.addWidget(self.attDate)

        self.loadAttBtn = QPushButton(self.attendanceTab)
        self.loadAttBtn.setObjectName(u"loadAttBtn")
        self.loadAttBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.attendanceFilters.addWidget(self.loadAttBtn)

        self.attFilterSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.attendanceFilters.addItem(self.attFilterSpacer)


        self.attendanceLayout.addLayout(self.attendanceFilters)

        self.attendanceTable = QTableWidget(self.attendanceTab)
        self.attendanceTable.setObjectName(u"attendanceTable")
        self.attendanceTable.setShowGrid(False)

        self.attendanceLayout.addWidget(self.attendanceTable)

        self.attendanceBottomButtons = QHBoxLayout()
        self.attendanceBottomButtons.setSpacing(12)
        self.attendanceBottomButtons.setObjectName(u"attendanceBottomButtons")
        self.attBtnSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.attendanceBottomButtons.addItem(self.attBtnSpacer)

        self.saveAttBtn = QPushButton(self.attendanceTab)
        self.saveAttBtn.setObjectName(u"saveAttBtn")
        self.saveAttBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.attendanceBottomButtons.addWidget(self.saveAttBtn)


        self.attendanceLayout.addLayout(self.attendanceBottomButtons)

        self.mainTabs.addTab(self.attendanceTab, "")
        self.reportsTab = QWidget()
        self.reportsTab.setObjectName(u"reportsTab")
        self.reportsLayout = QHBoxLayout(self.reportsTab)
        self.reportsLayout.setSpacing(24)
        self.reportsLayout.setObjectName(u"reportsLayout")
        self.reportsLayout.setContentsMargins(18, 18, 18, 18)
        self.reportSettings = QGroupBox(self.reportsTab)
        self.reportSettings.setObjectName(u"reportSettings")
        self.reportSettings.setMinimumSize(QSize(280, 0))
        self.reportSettings.setMaximumSize(QSize(280, 16777215))
        self.reportSettingsLayout = QVBoxLayout(self.reportSettings)
        self.reportSettingsLayout.setSpacing(14)
        self.reportSettingsLayout.setObjectName(u"reportSettingsLayout")
        self.reportTypeLabel = QLabel(self.reportSettings)
        self.reportTypeLabel.setObjectName(u"reportTypeLabel")

        self.reportSettingsLayout.addWidget(self.reportTypeLabel)

        self.reportTypeBox = QComboBox(self.reportSettings)
        self.reportTypeBox.addItem("")
        self.reportTypeBox.addItem("")
        self.reportTypeBox.addItem("")
        self.reportTypeBox.setObjectName(u"reportTypeBox")

        self.reportSettingsLayout.addWidget(self.reportTypeBox)

        self.reportGroupLabel = QLabel(self.reportSettings)
        self.reportGroupLabel.setObjectName(u"reportGroupLabel")

        self.reportSettingsLayout.addWidget(self.reportGroupLabel)

        self.reportGroupBox = QComboBox(self.reportSettings)
        self.reportGroupBox.setObjectName(u"reportGroupBox")

        self.reportSettingsLayout.addWidget(self.reportGroupBox)

        self.reportPeriodLabel = QLabel(self.reportSettings)
        self.reportPeriodLabel.setObjectName(u"reportPeriodLabel")

        self.reportSettingsLayout.addWidget(self.reportPeriodLabel)

        self.reportDates = QHBoxLayout()
        self.reportDates.setSpacing(6)
        self.reportDates.setObjectName(u"reportDates")
        self.reportDateFrom = QDateEdit(self.reportSettings)
        self.reportDateFrom.setObjectName(u"reportDateFrom")

        self.reportDates.addWidget(self.reportDateFrom)

        self.reportDateSeparator = QLabel(self.reportSettings)
        self.reportDateSeparator.setObjectName(u"reportDateSeparator")

        self.reportDates.addWidget(self.reportDateSeparator)

        self.reportDateTo = QDateEdit(self.reportSettings)
        self.reportDateTo.setObjectName(u"reportDateTo")

        self.reportDates.addWidget(self.reportDateTo)


        self.reportSettingsLayout.addLayout(self.reportDates)

        self.reportBtn = QPushButton(self.reportSettings)
        self.reportBtn.setObjectName(u"reportBtn")
        self.reportBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.reportSettingsLayout.addWidget(self.reportBtn)

        self.exportBtn = QPushButton(self.reportSettings)
        self.exportBtn.setObjectName(u"exportBtn")
        self.exportBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.exportBtn.setStyleSheet(u"   QPushButton#exportBtn {\n"
"    background-color: #059669;\n"
"    padding: 12px 32px;\n"
"    font-size: 14px;\n"
"   }\n"
"\n"
"   QPushButton#exportBtn:hover {\n"
"    background-color: #047857;\n"
"   }")

        self.reportSettingsLayout.addWidget(self.exportBtn)

        self.reportSettingsSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.reportSettingsLayout.addItem(self.reportSettingsSpacer)


        self.reportsLayout.addWidget(self.reportSettings)

        self.reportResults = QVBoxLayout()
        self.reportResults.setSpacing(12)
        self.reportResults.setObjectName(u"reportResults")
        self.reportTable = QTableWidget(self.reportsTab)
        self.reportTable.setObjectName(u"reportTable")
        self.reportTable.setShowGrid(False)

        self.reportResults.addWidget(self.reportTable)

        self.reportSummary = QTextEdit(self.reportsTab)
        self.reportSummary.setObjectName(u"reportSummary")
        self.reportSummary.setMinimumSize(QSize(0, 120))
        self.reportSummary.setMaximumSize(QSize(16777215, 150))
        self.reportSummary.setReadOnly(True)

        self.reportResults.addWidget(self.reportSummary)


        self.reportsLayout.addLayout(self.reportResults)

        self.mainTabs.addTab(self.reportsTab, "")

        self.mainLayout.addWidget(self.mainTabs)

        MainWindow.setCentralWidget(self.centralWidget)
        self.statusBar = QStatusBar(MainWindow)
        self.statusBar.setObjectName(u"statusBar")
        MainWindow.setStatusBar(self.statusBar)

        self.retranslateUi(MainWindow)

        self.mainTabs.setCurrentIndex(5)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u0423\u0447\u0435\u0442 \u0443\u0441\u043f\u0435\u0432\u0430\u0435\u043c\u043e\u0441\u0442\u0438 | \u0410\u043a\u0430\u0434\u0435\u043c\u0438\u044f \u0417\u043d\u0430\u043d\u0438\u0439", None))
        self.studentSearch.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\U0001f50d  \U0000041f\U0000043e\U00000438\U00000441\U0000043a \U0000043f\U0000043e \U00000424\U00000418\U0000041e \U00000438\U0000043b\U00000438 \U00000433\U00000440\U00000443\U0000043f\U0000043f\U00000435...", None))
        self.studentSearchBtn.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0430\u0439\u0442\u0438", None))
        self.studentAddBtn.setText(QCoreApplication.translate("MainWindow", u"+ \u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c", None))
        ___qtablewidgetitem = self.studentsTable.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"ID", None))
        ___qtablewidgetitem1 = self.studentsTable.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"\u0424\u0430\u043c\u0438\u043b\u0438\u044f", None))
        ___qtablewidgetitem2 = self.studentsTable.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"\u0418\u043c\u044f", None))
        ___qtablewidgetitem3 = self.studentsTable.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u0447\u0435\u0441\u0442\u0432\u043e", None))
        ___qtablewidgetitem4 = self.studentsTable.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"\u0413\u0440\u0443\u043f\u043f\u0430", None))
        ___qtablewidgetitem5 = self.studentsTable.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("MainWindow", u"\u0422\u0435\u043b\u0435\u0444\u043e\u043d", None))
        ___qtablewidgetitem6 = self.studentsTable.horizontalHeaderItem(6)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("MainWindow", u"Email", None))
        self.editBtn1.setText(QCoreApplication.translate("MainWindow", u"\u270f \u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c", None))
        self.deleteBtn1.setText(QCoreApplication.translate("MainWindow", u"\U0001f5d1 \U00000423\U00000434\U00000430\U0000043b\U00000438\U00000442\U0000044c", None))
        self.mainTabs.setTabText(self.mainTabs.indexOf(self.studentsTab), QCoreApplication.translate("MainWindow", u"\u0421\u0442\u0443\u0434\u0435\u043d\u0442\u044b", None))
        self.teacherSearch.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\U0001f50d  \U0000041f\U0000043e\U00000438\U00000441\U0000043a \U0000043f\U0000043e \U00000424\U00000418\U0000041e...", None))
        self.teacherSearchBtn.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0430\u0439\u0442\u0438", None))
        self.teacherAddBtn.setText(QCoreApplication.translate("MainWindow", u"+ \u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c", None))
        ___qtablewidgetitem7 = self.teachersTable.horizontalHeaderItem(0)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("MainWindow", u"ID", None))
        ___qtablewidgetitem8 = self.teachersTable.horizontalHeaderItem(1)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("MainWindow", u"\u0424\u0430\u043c\u0438\u043b\u0438\u044f", None))
        ___qtablewidgetitem9 = self.teachersTable.horizontalHeaderItem(2)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("MainWindow", u"\u0418\u043c\u044f", None))
        ___qtablewidgetitem10 = self.teachersTable.horizontalHeaderItem(3)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u0447\u0435\u0441\u0442\u0432\u043e", None))
        ___qtablewidgetitem11 = self.teachersTable.horizontalHeaderItem(4)
        ___qtablewidgetitem11.setText(QCoreApplication.translate("MainWindow", u"\u0422\u0435\u043b\u0435\u0444\u043e\u043d", None))
        self.editBtn2.setText(QCoreApplication.translate("MainWindow", u"\u270f \u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c", None))
        self.deleteBtn2.setText(QCoreApplication.translate("MainWindow", u"\U0001f5d1 \U00000423\U00000434\U00000430\U0000043b\U00000438\U00000442\U0000044c", None))
        self.mainTabs.setTabText(self.mainTabs.indexOf(self.teachersTab), QCoreApplication.translate("MainWindow", u"\u041f\u0440\u0435\u043f\u043e\u0434\u0430\u0432\u0430\u0442\u0435\u043b\u0438", None))
        self.groupSearch.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\U0001f50d  \U0000041f\U0000043e\U00000438\U00000441\U0000043a \U0000043f\U0000043e \U0000043d\U00000430\U00000437\U00000432\U00000430\U0000043d\U00000438\U0000044e \U00000438\U0000043b\U00000438 \U00000441\U0000043f\U00000435\U00000446\U00000438\U00000430\U0000043b\U0000044c\U0000043d\U0000043e\U00000441\U00000442\U00000438...", None))
        self.groupSearchBtn.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0430\u0439\u0442\u0438", None))
        self.groupAddBtn.setText(QCoreApplication.translate("MainWindow", u"+ \u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c", None))
        ___qtablewidgetitem12 = self.groupsTable.horizontalHeaderItem(0)
        ___qtablewidgetitem12.setText(QCoreApplication.translate("MainWindow", u"ID", None))
        ___qtablewidgetitem13 = self.groupsTable.horizontalHeaderItem(1)
        ___qtablewidgetitem13.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435", None))
        ___qtablewidgetitem14 = self.groupsTable.horizontalHeaderItem(2)
        ___qtablewidgetitem14.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043f\u0435\u0446\u0438\u0430\u043b\u044c\u043d\u043e\u0441\u0442\u044c", None))
        ___qtablewidgetitem15 = self.groupsTable.horizontalHeaderItem(3)
        ___qtablewidgetitem15.setText(QCoreApplication.translate("MainWindow", u"\u0413\u043e\u0434 \u043f\u043e\u0441\u0442\u0443\u043f\u043b\u0435\u043d\u0438\u044f", None))
        ___qtablewidgetitem16 = self.groupsTable.horizontalHeaderItem(4)
        ___qtablewidgetitem16.setText(QCoreApplication.translate("MainWindow", u"\u0413\u043e\u0434 \u0432\u044b\u043f\u0443\u0441\u043a\u0430", None))
        self.editBtn3.setText(QCoreApplication.translate("MainWindow", u"\u270f \u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c", None))
        self.deleteBtn3.setText(QCoreApplication.translate("MainWindow", u"\U0001f5d1 \U00000423\U00000434\U00000430\U0000043b\U00000438\U00000442\U0000044c", None))
        self.mainTabs.setTabText(self.mainTabs.indexOf(self.groupsTab), QCoreApplication.translate("MainWindow", u"\u0413\u0440\u0443\u043f\u043f\u044b", None))
        self.journalGroupLabel.setText(QCoreApplication.translate("MainWindow", u"\u0413\u0440\u0443\u043f\u043f\u0430:", None))
        self.journalDisciplineLabel.setText(QCoreApplication.translate("MainWindow", u"\u0414\u0438\u0441\u0446\u0438\u043f\u043b\u0438\u043d\u0430:", None))
        self.journalDateFromLabel.setText(QCoreApplication.translate("MainWindow", u"\u0421:", None))
        self.journalDateToLabel.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e:", None))
        self.loadJournalBtn.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0430\u0433\u0440\u0443\u0437\u0438\u0442\u044c", None))
        self.saveJournalBtn.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.mainTabs.setTabText(self.mainTabs.indexOf(self.journalTab), QCoreApplication.translate("MainWindow", u"\u0416\u0443\u0440\u043d\u0430\u043b", None))
        self.attGroupLabel.setText(QCoreApplication.translate("MainWindow", u"\u0413\u0440\u0443\u043f\u043f\u0430:", None))
        self.attDisciplineLabel.setText(QCoreApplication.translate("MainWindow", u"\u0414\u0438\u0441\u0446\u0438\u043f\u043b\u0438\u043d\u0430:", None))
        self.attDateLabel.setText(QCoreApplication.translate("MainWindow", u"\u0414\u0430\u0442\u0430:", None))
        self.loadAttBtn.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0430\u0433\u0440\u0443\u0437\u0438\u0442\u044c", None))
        self.saveAttBtn.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c \u0432\u0441\u0451", None))
        self.mainTabs.setTabText(self.mainTabs.indexOf(self.attendanceTab), QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0441\u0435\u0449\u0430\u0435\u043c\u043e\u0441\u0442\u044c", None))
        self.reportSettings.setTitle(QCoreApplication.translate("MainWindow", u"\u041f\u0430\u0440\u0430\u043c\u0435\u0442\u0440\u044b \u043e\u0442\u0447\u0435\u0442\u0430", None))
        self.reportTypeLabel.setText(QCoreApplication.translate("MainWindow", u"\u0422\u0438\u043f \u043e\u0442\u0447\u0435\u0442\u0430:", None))
        self.reportTypeBox.setItemText(0, QCoreApplication.translate("MainWindow", u"\u0423\u0441\u043f\u0435\u0432\u0430\u0435\u043c\u043e\u0441\u0442\u044c \u043f\u043e \u0433\u0440\u0443\u043f\u043f\u0435", None))
        self.reportTypeBox.setItemText(1, QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0441\u0435\u0449\u0430\u0435\u043c\u043e\u0441\u0442\u044c \u043f\u043e \u0433\u0440\u0443\u043f\u043f\u0435", None))
        self.reportTypeBox.setItemText(2, QCoreApplication.translate("MainWindow", u"\u0421\u0432\u043e\u0434\u043a\u0430 \u043f\u043e \u0441\u0442\u0443\u0434\u0435\u043d\u0442\u0443", None))

        self.reportGroupLabel.setText(QCoreApplication.translate("MainWindow", u"\u0413\u0440\u0443\u043f\u043f\u0430 / \u0421\u0442\u0443\u0434\u0435\u043d\u0442:", None))
        self.reportPeriodLabel.setText(QCoreApplication.translate("MainWindow", u"\u041f\u0435\u0440\u0438\u043e\u0434:", None))
        self.reportDateSeparator.setText(QCoreApplication.translate("MainWindow", u"\u2014", None))
        self.reportBtn.setText(QCoreApplication.translate("MainWindow", u"\u0421\u0444\u043e\u0440\u043c\u0438\u0440\u043e\u0432\u0430\u0442\u044c", None))
        self.exportBtn.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c Excel", None))
        self.reportSummary.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u0421\u0432\u043e\u0434\u043a\u0430 \u043e\u0442\u0447\u0435\u0442\u0430...", None))
        self.mainTabs.setTabText(self.mainTabs.indexOf(self.reportsTab), QCoreApplication.translate("MainWindow", u"\u041e\u0442\u0447\u0435\u0442\u044b", None))
    # retranslateUi

