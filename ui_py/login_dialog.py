# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login_dialog.ui'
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
from PySide6.QtWidgets import (QApplication, QDialog, QFrame, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QVBoxLayout,
    QWidget)

class Ui_LoginDialog(object):
    def setupUi(self, LoginDialog):
        if not LoginDialog.objectName():
            LoginDialog.setObjectName(u"LoginDialog")
        LoginDialog.resize(450, 550)
        LoginDialog.setMinimumSize(QSize(450, 550))
        LoginDialog.setMaximumSize(QSize(450, 550))
        LoginDialog.setStyleSheet(u"QDialog {\n"
"    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,\n"
"        stop:0 #667eea, stop:1 #764ba2);\n"
"   }\n"
"\n"
"   /* \u041a\u043e\u043d\u0442\u0435\u0439\u043d\u0435\u0440 \u0434\u043b\u044f \u0444\u043e\u0440\u043c\u044b */\n"
"   QFrame#formContainer {\n"
"    background-color: rgba(255, 255, 255, 0.95);\n"
"    border-radius: 15px;\n"
"   }\n"
"\n"
"   /* \u0417\u0430\u0433\u043e\u043b\u043e\u0432\u043e\u043a */\n"
"   QLabel#titleLabel {\n"
"    color: #2d3748;\n"
"    font-size: 20px;\n"
"    font-weight: bold;\n"
"   }\n"
"\n"
"   QLabel#subtitleLabel {\n"
"    color: #718096;\n"
"    font-size: 13px;\n"
"   }\n"
"\n"
"   /* \u0413\u043e\u0440\u0438\u0437\u043e\u043d\u0442\u0430\u043b\u044c\u043d\u0430\u044f \u043b\u0438\u043d\u0438\u044f */\n"
"   QFrame#separator {\n"
"    background-color: #e2e8f0;\n"
"    max-height: 2px;\n"
"    border-radius: 1px;\n"
"    margin: 5px 0px;\n"
"   }\n"
"\n"
"   /* \u041c\u0435\u0442\u043a\u0438 \u043f\u043e\u043b\u0435\u0439 */\n"
"   QLabel#log"
                        "inLabel, QLabel#passwordLabel, QLabel#roleLabel {\n"
"    color: #4a5568;\n"
"    font-size: 13px;\n"
"    font-weight: bold;\n"
"   }\n"
"\n"
"   /* \u041f\u043e\u043b\u044f \u0432\u0432\u043e\u0434\u0430 */\n"
"   QLineEdit {\n"
"    padding: 12px 15px;\n"
"    border: 2px solid #e2e8f0;\n"
"    border-radius: 8px;\n"
"    background-color: #f7fafc;\n"
"    font-size: 14px;\n"
"    color: #2d3748;\n"
"    min-height: 20px;\n"
"   }\n"
"\n"
"   QLineEdit:focus {\n"
"    border-color: #667eea;\n"
"    background-color: white;\n"
"   }\n"
"\n"
"   QLineEdit:hover {\n"
"    border-color: #a0aec0;\n"
"    background-color: white;\n"
"   }\n"
"\n"
"   QLineEdit::placeholder {\n"
"    color: #a0aec0;\n"
"   }\n"
"\n"
"   /* \u0412\u044b\u043f\u0430\u0434\u0430\u044e\u0449\u0438\u0439 \u0441\u043f\u0438\u0441\u043e\u043a */\n"
"   QComboBox {\n"
"    padding: 12px 15px;\n"
"    border: 2px solid #e2e8f0;\n"
"    border-radius: 8px;\n"
"    background-color: #f7fafc;\n"
"    font-size: 14px;\n"
"    color: #2d3748;\n"
""
                        "    min-height: 20px;\n"
"   }\n"
"\n"
"   QComboBox:focus {\n"
"    border-color: #667eea;\n"
"    background-color: white;\n"
"   }\n"
"\n"
"   QComboBox:hover {\n"
"    border-color: #a0aec0;\n"
"    background-color: white;\n"
"   }\n"
"\n"
"   QComboBox::drop-down {\n"
"    border: none;\n"
"    padding-right: 15px;\n"
"   }\n"
"\n"
"   QComboBox QAbstractItemView {\n"
"    background-color: white;\n"
"    border: 1px solid #e2e8f0;\n"
"    border-radius: 4px;\n"
"    padding: 5px;\n"
"    selection-background-color: #667eea;\n"
"    selection-color: white;\n"
"   }\n"
"\n"
"   /* \u041a\u043d\u043e\u043f\u043a\u0430 \u0412\u043e\u0439\u0442\u0438 */\n"
"   QPushButton#loginButton {\n"
"    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0 #667eea, stop:1 #764ba2);\n"
"    color: white;\n"
"    padding: 14px;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    font-size: 15px;\n"
"    font-weight: bold;\n"
"    min-height: 45px;\n"
"   }\n"
"\n"
"   QPushButton#loginButton:hover"
                        " {\n"
"    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0 #5a67d8, stop:1 #6b46a1);\n"
"   }\n"
"\n"
"   QPushButton#loginButton:pressed {\n"
"    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,\n"
"        stop:0 #4c51bf, stop:1 #553c9a);\n"
"   }\n"
"\n"
"   /* \u041a\u043d\u043e\u043f\u043a\u0430 \u0412\u044b\u0445\u043e\u0434 */\n"
"   QPushButton#cancelButton {\n"
"    background-color: transparent;\n"
"    color: #718096;\n"
"    padding: 14px;\n"
"    border: 2px solid #e2e8f0;\n"
"    border-radius: 8px;\n"
"    font-size: 15px;\n"
"    font-weight: bold;\n"
"    min-height: 45px;\n"
"   }\n"
"\n"
"   QPushButton#cancelButton:hover {\n"
"    background-color: #f7fafc;\n"
"    color: #4a5568;\n"
"    border-color: #a0aec0;\n"
"   }\n"
"\n"
"   QPushButton#cancelButton:pressed {\n"
"    background-color: #edf2f7;\n"
"   }\n"
"\n"
"   /* \u0421\u043e\u043e\u0431\u0449\u0435\u043d\u0438\u0435 \u043e\u0431 \u043e\u0448\u0438\u0431\u043a\u0435 */\n"
"   QLabel#errorLabel {\n"
"   "
                        " color: #e53e3e;\n"
"    font-size: 13px;\n"
"    font-weight: bold;\n"
"    background-color: #fff5f5;\n"
"    border: 1px solid #fed7d7;\n"
"    border-radius: 6px;\n"
"    padding: 10px;\n"
"   }\n"
"\n"
"   /* \u041b\u043e\u0433\u043e\u0442\u0438\u043f */\n"
"   QLabel#logoLabel {\n"
"    font-size: 56px;\n"
"   }")
        self.mainLayout = QVBoxLayout(LoginDialog)
        self.mainLayout.setSpacing(0)
        self.mainLayout.setObjectName(u"mainLayout")
        self.mainLayout.setContentsMargins(30, 30, 30, 30)
        self.formContainer = QFrame(LoginDialog)
        self.formContainer.setObjectName(u"formContainer")
        self.formContainer.setFrameShape(QFrame.Shape.StyledPanel)
        self.formContainer.setFrameShadow(QFrame.Shadow.Raised)
        self.formLayout = QVBoxLayout(self.formContainer)
        self.formLayout.setSpacing(12)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(30, 25, 30, 30)
        self.titleLabel = QLabel(self.formContainer)
        self.titleLabel.setObjectName(u"titleLabel")
        self.titleLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.formLayout.addWidget(self.titleLabel)

        self.subtitleLabel = QLabel(self.formContainer)
        self.subtitleLabel.setObjectName(u"subtitleLabel")
        self.subtitleLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.formLayout.addWidget(self.subtitleLabel)

        self.separator = QFrame(self.formContainer)
        self.separator.setObjectName(u"separator")
        self.separator.setMinimumSize(QSize(0, 2))
        self.separator.setFrameShape(QFrame.Shape.HLine)
        self.separator.setFrameShadow(QFrame.Shadow.Sunken)

        self.formLayout.addWidget(self.separator)

        self.loginLineEdit = QLineEdit(self.formContainer)
        self.loginLineEdit.setObjectName(u"loginLineEdit")
        self.loginLineEdit.setMinimumSize(QSize(0, 48))

        self.formLayout.addWidget(self.loginLineEdit)

        self.passwordLineEdit = QLineEdit(self.formContainer)
        self.passwordLineEdit.setObjectName(u"passwordLineEdit")
        self.passwordLineEdit.setMinimumSize(QSize(0, 48))
        self.passwordLineEdit.setEchoMode(QLineEdit.EchoMode.Password)

        self.formLayout.addWidget(self.passwordLineEdit)

        self.loginButton = QPushButton(self.formContainer)
        self.loginButton.setObjectName(u"loginButton")
        self.loginButton.setMinimumSize(QSize(0, 55))
        self.loginButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.formLayout.addWidget(self.loginButton)

        self.cancelButton = QPushButton(self.formContainer)
        self.cancelButton.setObjectName(u"cancelButton")
        self.cancelButton.setMinimumSize(QSize(0, 55))
        self.cancelButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.formLayout.addWidget(self.cancelButton)


        self.mainLayout.addWidget(self.formContainer)


        self.retranslateUi(LoginDialog)

        QMetaObject.connectSlotsByName(LoginDialog)
    # setupUi

    def retranslateUi(self, LoginDialog):
        LoginDialog.setWindowTitle(QCoreApplication.translate("LoginDialog", u"\u0412\u0445\u043e\u0434 \u0432 \u0441\u0438\u0441\u0442\u0435\u043c\u0443 | \u0410\u043a\u0430\u0434\u0435\u043c\u0438\u044f \u0417\u043d\u0430\u043d\u0438\u0439", None))
        self.titleLabel.setText(QCoreApplication.translate("LoginDialog", u"\u0423\u0447\u0435\u0442 \u0443\u0441\u043f\u0435\u0432\u0430\u0435\u043c\u043e\u0441\u0442\u0438", None))
        self.subtitleLabel.setText(QCoreApplication.translate("LoginDialog", u"\u0412\u043e\u0439\u0434\u0438\u0442\u0435 \u0432 \u0441\u0438\u0441\u0442\u0435\u043c\u0443 \u0434\u043b\u044f \u043f\u0440\u043e\u0434\u043e\u043b\u0436\u0435\u043d\u0438\u044f \u0440\u0430\u0431\u043e\u0442\u044b", None))
        self.loginLineEdit.setPlaceholderText(QCoreApplication.translate("LoginDialog", u"\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u043b\u043e\u0433\u0438\u043d", None))
        self.passwordLineEdit.setPlaceholderText(QCoreApplication.translate("LoginDialog", u"\u0412\u0432\u0435\u0434\u0438\u0442\u0435 \u043f\u0430\u0440\u043e\u043b\u044c", None))
        self.loginButton.setText(QCoreApplication.translate("LoginDialog", u"\u0412\u043e\u0439\u0442\u0438", None))
        self.cancelButton.setText(QCoreApplication.translate("LoginDialog", u"\u0412\u044b\u0445\u043e\u0434", None))
    # retranslateUi

