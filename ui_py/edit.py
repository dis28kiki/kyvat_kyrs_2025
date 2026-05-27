# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'edit_dialog.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QDialog,
    QFormLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QSpacerItem, QSpinBox,
    QStackedWidget, QVBoxLayout, QWidget)

class Ui_EditDialog(object):
    def setupUi(self, EditDialog):
        if not EditDialog.objectName():
            EditDialog.setObjectName(u"EditDialog")
        EditDialog.resize(450, 300)
        EditDialog.setStyleSheet(u"\n"
"QDialog {\n"
"    background: #ffffff;\n"
"}\n"
"QLabel {\n"
"    color: #1f2d3d;\n"
"    font-size: 13px;\n"
"}\n"
"QLineEdit, QComboBox, QDateEdit, QSpinBox {\n"
"    background: #ffffff;\n"
"    border: 1px solid #b9d9f2;\n"
"    border-radius: 6px;\n"
"    padding: 6px 8px;\n"
"    color: #1f2d3d;\n"
"    selection-background-color: #8ecae6;\n"
"    selection-color: #ffffff;\n"
"}\n"
"QLineEdit:focus, QComboBox:focus, QDateEdit:focus, QSpinBox:focus {\n"
"    border: 1px solid #4ea8de;\n"
"    background: #f7fbff;\n"
"}\n"
"QComboBox::drop-down {\n"
"    border: none;\n"
"    width: 22px;\n"
"}\n"
"QComboBox::down-arrow {\n"
"    image: none;\n"
"    width: 0px;\n"
"    height: 0px;\n"
"}\n"
"QComboBox QAbstractItemView {\n"
"    background: #ffffff;\n"
"    color: #1f2d3d;\n"
"    border: 1px solid #9fd0f0;\n"
"    selection-background-color: #d9efff;\n"
"    selection-color: #1f2d3d;\n"
"    outline: 0;\n"
"}\n"
"QComboBox QAbstractItemView::item {\n"
"    min-height: 24px;\n"
"    padding: 4px 8px;"
                        "\n"
"}\n"
"QComboBox QAbstractItemView::item:selected {\n"
"    background: #d9efff;\n"
"    color: #1f2d3d;\n"
"}\n"
"QPushButton {\n"
"    background: #eaf6ff;\n"
"    color: #1f2d3d;\n"
"    border: 1px solid #9fd0f0;\n"
"    border-radius: 6px;\n"
"    padding: 7px 16px;\n"
"}\n"
"QPushButton:hover {\n"
"    background: #d9efff;\n"
"}\n"
"QPushButton:pressed {\n"
"    background: #c7e7fb;\n"
"}\n"
"#saveButton {\n"
"    background: #4ea8de;\n"
"    color: #ffffff;\n"
"    border: 1px solid #3b93c7;\n"
"}\n"
"#saveButton:hover {\n"
"    background: #3f99cf;\n"
"}\n"
"#saveButton:pressed {\n"
"    background: #338bbc;\n"
"}\n"
"QStackedWidget {\n"
"    background: #ffffff;\n"
"    border: 1px solid #d6e8f5;\n"
"    border-radius: 10px;\n"
"}\n"
"")
        self.verticalLayout = QVBoxLayout(EditDialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.editStack = QStackedWidget(EditDialog)
        self.editStack.setObjectName(u"editStack")
        self.pageStudent = QWidget()
        self.pageStudent.setObjectName(u"pageStudent")
        self.formLayoutStudent = QFormLayout(self.pageStudent)
        self.formLayoutStudent.setObjectName(u"formLayoutStudent")
        self.labelStudentLastName = QLabel(self.pageStudent)
        self.labelStudentLastName.setObjectName(u"labelStudentLastName")

        self.formLayoutStudent.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelStudentLastName)

        self.studentLastName = QLineEdit(self.pageStudent)
        self.studentLastName.setObjectName(u"studentLastName")

        self.formLayoutStudent.setWidget(0, QFormLayout.ItemRole.FieldRole, self.studentLastName)

        self.labelStudentFirstName = QLabel(self.pageStudent)
        self.labelStudentFirstName.setObjectName(u"labelStudentFirstName")

        self.formLayoutStudent.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelStudentFirstName)

        self.studentFirstName = QLineEdit(self.pageStudent)
        self.studentFirstName.setObjectName(u"studentFirstName")

        self.formLayoutStudent.setWidget(1, QFormLayout.ItemRole.FieldRole, self.studentFirstName)

        self.labelStudentMiddleName = QLabel(self.pageStudent)
        self.labelStudentMiddleName.setObjectName(u"labelStudentMiddleName")

        self.formLayoutStudent.setWidget(2, QFormLayout.ItemRole.LabelRole, self.labelStudentMiddleName)

        self.studentMiddleName = QLineEdit(self.pageStudent)
        self.studentMiddleName.setObjectName(u"studentMiddleName")

        self.formLayoutStudent.setWidget(2, QFormLayout.ItemRole.FieldRole, self.studentMiddleName)

        self.labelStudentGroup = QLabel(self.pageStudent)
        self.labelStudentGroup.setObjectName(u"labelStudentGroup")

        self.formLayoutStudent.setWidget(3, QFormLayout.ItemRole.LabelRole, self.labelStudentGroup)

        self.studentGroup = QComboBox(self.pageStudent)
        self.studentGroup.setObjectName(u"studentGroup")

        self.formLayoutStudent.setWidget(3, QFormLayout.ItemRole.FieldRole, self.studentGroup)

        self.labelStudentPhone = QLabel(self.pageStudent)
        self.labelStudentPhone.setObjectName(u"labelStudentPhone")

        self.formLayoutStudent.setWidget(4, QFormLayout.ItemRole.LabelRole, self.labelStudentPhone)

        self.studentPhone = QLineEdit(self.pageStudent)
        self.studentPhone.setObjectName(u"studentPhone")

        self.formLayoutStudent.setWidget(4, QFormLayout.ItemRole.FieldRole, self.studentPhone)

        self.labelStudentEmail = QLabel(self.pageStudent)
        self.labelStudentEmail.setObjectName(u"labelStudentEmail")

        self.formLayoutStudent.setWidget(5, QFormLayout.ItemRole.LabelRole, self.labelStudentEmail)

        self.studentEmail = QLineEdit(self.pageStudent)
        self.studentEmail.setObjectName(u"studentEmail")

        self.formLayoutStudent.setWidget(5, QFormLayout.ItemRole.FieldRole, self.studentEmail)

        self.labelStudentBirthDate = QLabel(self.pageStudent)
        self.labelStudentBirthDate.setObjectName(u"labelStudentBirthDate")

        self.formLayoutStudent.setWidget(6, QFormLayout.ItemRole.LabelRole, self.labelStudentBirthDate)

        self.studentBirthDate = QDateEdit(self.pageStudent)
        self.studentBirthDate.setObjectName(u"studentBirthDate")
        self.studentBirthDate.setCalendarPopup(True)

        self.formLayoutStudent.setWidget(6, QFormLayout.ItemRole.FieldRole, self.studentBirthDate)

        self.editStack.addWidget(self.pageStudent)
        self.pageTeacher = QWidget()
        self.pageTeacher.setObjectName(u"pageTeacher")
        self.formLayoutTeacher = QFormLayout(self.pageTeacher)
        self.formLayoutTeacher.setObjectName(u"formLayoutTeacher")
        self.labelTeacherLastName = QLabel(self.pageTeacher)
        self.labelTeacherLastName.setObjectName(u"labelTeacherLastName")

        self.formLayoutTeacher.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelTeacherLastName)

        self.teacherLastName = QLineEdit(self.pageTeacher)
        self.teacherLastName.setObjectName(u"teacherLastName")

        self.formLayoutTeacher.setWidget(0, QFormLayout.ItemRole.FieldRole, self.teacherLastName)

        self.labelTeacherFirstName = QLabel(self.pageTeacher)
        self.labelTeacherFirstName.setObjectName(u"labelTeacherFirstName")

        self.formLayoutTeacher.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelTeacherFirstName)

        self.teacherFirstName = QLineEdit(self.pageTeacher)
        self.teacherFirstName.setObjectName(u"teacherFirstName")

        self.formLayoutTeacher.setWidget(1, QFormLayout.ItemRole.FieldRole, self.teacherFirstName)

        self.labelTeacherMiddleName = QLabel(self.pageTeacher)
        self.labelTeacherMiddleName.setObjectName(u"labelTeacherMiddleName")

        self.formLayoutTeacher.setWidget(2, QFormLayout.ItemRole.LabelRole, self.labelTeacherMiddleName)

        self.teacherMiddleName = QLineEdit(self.pageTeacher)
        self.teacherMiddleName.setObjectName(u"teacherMiddleName")

        self.formLayoutTeacher.setWidget(2, QFormLayout.ItemRole.FieldRole, self.teacherMiddleName)

        self.labelTeacherPhone = QLabel(self.pageTeacher)
        self.labelTeacherPhone.setObjectName(u"labelTeacherPhone")

        self.formLayoutTeacher.setWidget(3, QFormLayout.ItemRole.LabelRole, self.labelTeacherPhone)

        self.teacherPhone = QLineEdit(self.pageTeacher)
        self.teacherPhone.setObjectName(u"teacherPhone")

        self.formLayoutTeacher.setWidget(3, QFormLayout.ItemRole.FieldRole, self.teacherPhone)

        self.editStack.addWidget(self.pageTeacher)
        self.pageGroup = QWidget()
        self.pageGroup.setObjectName(u"pageGroup")
        self.formLayoutGroup = QFormLayout(self.pageGroup)
        self.formLayoutGroup.setObjectName(u"formLayoutGroup")
        self.labelGroupName = QLabel(self.pageGroup)
        self.labelGroupName.setObjectName(u"labelGroupName")

        self.formLayoutGroup.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelGroupName)

        self.groupName = QLineEdit(self.pageGroup)
        self.groupName.setObjectName(u"groupName")

        self.formLayoutGroup.setWidget(0, QFormLayout.ItemRole.FieldRole, self.groupName)

        self.labelGroupSpecialty = QLabel(self.pageGroup)
        self.labelGroupSpecialty.setObjectName(u"labelGroupSpecialty")

        self.formLayoutGroup.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelGroupSpecialty)

        self.groupSpecialty = QComboBox(self.pageGroup)
        self.groupSpecialty.setObjectName(u"groupSpecialty")

        self.formLayoutGroup.setWidget(1, QFormLayout.ItemRole.FieldRole, self.groupSpecialty)

        self.labelGroupAdmissionYear = QLabel(self.pageGroup)
        self.labelGroupAdmissionYear.setObjectName(u"labelGroupAdmissionYear")

        self.formLayoutGroup.setWidget(2, QFormLayout.ItemRole.LabelRole, self.labelGroupAdmissionYear)

        self.groupAdmissionYear = QSpinBox(self.pageGroup)
        self.groupAdmissionYear.setObjectName(u"groupAdmissionYear")
        self.groupAdmissionYear.setMinimum(1900)
        self.groupAdmissionYear.setMaximum(2100)

        self.formLayoutGroup.setWidget(2, QFormLayout.ItemRole.FieldRole, self.groupAdmissionYear)

        self.labelGroupGraduationYear = QLabel(self.pageGroup)
        self.labelGroupGraduationYear.setObjectName(u"labelGroupGraduationYear")

        self.formLayoutGroup.setWidget(3, QFormLayout.ItemRole.LabelRole, self.labelGroupGraduationYear)

        self.groupGraduationYear = QSpinBox(self.pageGroup)
        self.groupGraduationYear.setObjectName(u"groupGraduationYear")
        self.groupGraduationYear.setMinimum(1900)
        self.groupGraduationYear.setMaximum(2100)

        self.formLayoutGroup.setWidget(3, QFormLayout.ItemRole.FieldRole, self.groupGraduationYear)

        self.editStack.addWidget(self.pageGroup)

        self.verticalLayout.addWidget(self.editStack)

        self.buttonLayout = QHBoxLayout()
        self.buttonLayout.setObjectName(u"buttonLayout")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.buttonLayout.addItem(self.horizontalSpacer)

        self.saveButton = QPushButton(EditDialog)
        self.saveButton.setObjectName(u"saveButton")

        self.buttonLayout.addWidget(self.saveButton)

        self.cancelButton = QPushButton(EditDialog)
        self.cancelButton.setObjectName(u"cancelButton")

        self.buttonLayout.addWidget(self.cancelButton)


        self.verticalLayout.addLayout(self.buttonLayout)


        self.retranslateUi(EditDialog)

        QMetaObject.connectSlotsByName(EditDialog)
    # setupUi

    def retranslateUi(self, EditDialog):
        EditDialog.setWindowTitle("")
        self.labelStudentLastName.setText(QCoreApplication.translate("EditDialog", u"\u0424\u0430\u043c\u0438\u043b\u0438\u044f*", None))
        self.labelStudentFirstName.setText(QCoreApplication.translate("EditDialog", u"\u0418\u043c\u044f*", None))
        self.labelStudentMiddleName.setText(QCoreApplication.translate("EditDialog", u"\u041e\u0442\u0447\u0435\u0441\u0442\u0432\u043e", None))
        self.labelStudentGroup.setText(QCoreApplication.translate("EditDialog", u"\u0413\u0440\u0443\u043f\u043f\u0430", None))
        self.labelStudentPhone.setText(QCoreApplication.translate("EditDialog", u"\u0422\u0435\u043b\u0435\u0444\u043e\u043d", None))
        self.labelStudentEmail.setText(QCoreApplication.translate("EditDialog", u"Email", None))
        self.labelStudentBirthDate.setText(QCoreApplication.translate("EditDialog", u"\u0414\u0430\u0442\u0430 \u0440\u043e\u0436\u0434\u0435\u043d\u0438\u044f", None))
        self.labelTeacherLastName.setText(QCoreApplication.translate("EditDialog", u"\u0424\u0430\u043c\u0438\u043b\u0438\u044f*", None))
        self.labelTeacherFirstName.setText(QCoreApplication.translate("EditDialog", u"\u0418\u043c\u044f*", None))
        self.labelTeacherMiddleName.setText(QCoreApplication.translate("EditDialog", u"\u041e\u0442\u0447\u0435\u0441\u0442\u0432\u043e", None))
        self.labelTeacherPhone.setText(QCoreApplication.translate("EditDialog", u"\u0422\u0435\u043b\u0435\u0444\u043e\u043d", None))
        self.labelGroupName.setText(QCoreApplication.translate("EditDialog", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435*", None))
        self.labelGroupSpecialty.setText(QCoreApplication.translate("EditDialog", u"\u0421\u043f\u0435\u0446\u0438\u0430\u043b\u044c\u043d\u043e\u0441\u0442\u044c", None))
        self.labelGroupAdmissionYear.setText(QCoreApplication.translate("EditDialog", u"\u0413\u043e\u0434 \u043f\u043e\u0441\u0442\u0443\u043f\u043b\u0435\u043d\u0438\u044f", None))
        self.labelGroupGraduationYear.setText(QCoreApplication.translate("EditDialog", u"\u0413\u043e\u0434 \u0432\u044b\u043f\u0443\u0441\u043a\u0430", None))
        self.saveButton.setText(QCoreApplication.translate("EditDialog", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.cancelButton.setText(QCoreApplication.translate("EditDialog", u"\u041e\u0442\u043c\u0435\u043d\u0430", None))
    # retranslateUi

