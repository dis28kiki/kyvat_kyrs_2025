"""
Главный модуль приложения "Учет успеваемости и посещаемости"
Академия Знаний
"""

import sys
import os
from datetime import datetime
from PySide6.QtWidgets import QFileDialog

from PySide6.QtCore import QDate, Qt
from PySide6.QtWidgets import (
    QAbstractItemView,
    QApplication,
    QComboBox,
    QDialog,
    QHeaderView,
    QMainWindow,
    QMessageBox,
    QTableWidgetItem,
)

from database import Database
from ui_py.edit import Ui_EditDialog
from ui_py.login_dialog import Ui_LoginDialog
from ui_py.main_window import Ui_MainWindow

# Глобальный объект БД
db = Database()


class LoginDialog(QDialog):
    """Окно входа в систему."""

    def __init__(self):
        super().__init__()
        self.ui = Ui_LoginDialog()
        self.ui.setupUi(self)

        self.ui.loginButton.clicked.connect(self.login)
        self.ui.cancelButton.clicked.connect(self.reject)

    def login(self):
        """Проверка логина и пароля через БД."""
        login = self.ui.loginLineEdit.text().strip()
        password = self.ui.passwordLineEdit.text().strip()

        if not login:
            QMessageBox.warning(self, "Ошибка", "Введите логин")
            return

        if not password:
            QMessageBox.warning(self, "Ошибка", "Введите пароль")
            return

        user = db.check_user(login, password)

        if user:
            self.user_data = user
            self.accept()
        else:
            QMessageBox.critical(self, "Ошибка", "Неверный логин или пароль")
            self.ui.passwordLineEdit.clear()

    def get_user_data(self):
        """Возвращает данные вошедшего пользователя."""
        return self.user_data


class EditDialog(QDialog):
    """Универсальный диалог добавления/редактирования."""

    def __init__(self, mode="student", edit_data=None):
        """
        Args:
            mode (str): "student", "teacher", "group"
            edit_data (dict, optional): Данные для редактирования
        """
        super().__init__()
        self.ui = Ui_EditDialog()
        self.ui.setupUi(self)

        self.mode = mode
        self.edit_data = edit_data
        self.item_id = None  # ID редактируемой записи

        # Настройка заголовка и страницы
        self.setup_mode()

        # Загрузка данных в выпадающие списки
        self.load_combos()

        # Если редактирование — заполняем поля
        if edit_data:
            self.item_id = edit_data.get("id")
            self.fill_fields()

        # Подключаем кнопки
        self.ui.saveButton.clicked.connect(self.save)
        self.ui.cancelButton.clicked.connect(self.reject)

    def setup_mode(self):
        """Настройка режима диалога."""
        titles = {
            "student": ("Добавить студента", "Редактировать студента"),
            "teacher": ("Добавить преподавателя", "Редактировать преподавателя"),
            "group": ("Добавить группу", "Редактировать группу"),
        }
        pages = {"student": 0, "teacher": 1, "group": 2}

        add_title, edit_title = titles.get(self.mode, ("", ""))
        page = pages.get(self.mode, 0)

        self.ui.editStack.setCurrentIndex(page)
        self.setWindowTitle(edit_title if self.edit_data else add_title)

    def load_combos(self):
        """Загрузка данных в выпадающие списки."""
        if self.mode == "student":
            groups = db.get_groups()
            self.ui.studentGroup.clear()
            self.ui.studentGroup.addItem("— не выбрана —", None)
            for group in groups:
                name = group["название"] or f"Группа {group['Id']}"
                self.ui.studentGroup.addItem(name, group["Id"])

        elif self.mode == "group":
            specialties = db.get_specialties()
            self.ui.groupSpecialty.clear()
            self.ui.groupSpecialty.addItem("— не выбрана —", None)
            for spec in specialties:
                self.ui.groupSpecialty.addItem(spec["название"], spec["Id"])

    def fill_fields(self):
        """Заполнение полей данными для редактирования."""
        if self.mode == "student":
            self.ui.studentLastName.setText(self.edit_data.get("фамилия", ""))
            self.ui.studentFirstName.setText(self.edit_data.get("имя", ""))
            self.ui.studentMiddleName.setText(self.edit_data.get("отчество", ""))

            group_id = self.edit_data.get("группа_Id")
            if group_id:
                index = self.ui.studentGroup.findData(group_id)
                if index >= 0:
                    self.ui.studentGroup.setCurrentIndex(index)

            self.ui.studentPhone.setText(self.edit_data.get("телефон", ""))
            self.ui.studentEmail.setText(self.edit_data.get("email", ""))

            birth = self.edit_data.get("дата_рождения")
            if birth:
                date = QDate.fromString(birth, "yyyy-MM-dd")
                if date.isValid():
                    self.ui.studentBirthDate.setDate(date)

        elif self.mode == "teacher":
            self.ui.teacherLastName.setText(self.edit_data.get("фамилия", ""))
            self.ui.teacherFirstName.setText(self.edit_data.get("имя", ""))
            self.ui.teacherMiddleName.setText(self.edit_data.get("отчество", ""))
            self.ui.teacherPhone.setText(self.edit_data.get("телефон", ""))

        elif self.mode == "group":
            self.ui.groupName.setText(self.edit_data.get("название", ""))

            spec_id = self.edit_data.get("специальность_Id")
            if spec_id:
                index = self.ui.groupSpecialty.findData(spec_id)
                if index >= 0:
                    self.ui.groupSpecialty.setCurrentIndex(index)

            admission = self.edit_data.get("год_поступления")
            if admission:
                self.ui.groupAdmissionYear.setValue(int(admission))

            graduation = self.edit_data.get("год_выпуска")
            if graduation:
                self.ui.groupGraduationYear.setValue(int(graduation))

    def save(self):
        """Сохранение данных в БД."""
        if self.mode == "student":
            if not self._save_student():
                return
        elif self.mode == "teacher":
            if not self._save_teacher():
                return
        elif self.mode == "group":
            if not self._save_group():
                return

        self.accept()

    # ============ СОХРАНЕНИЕ СТУДЕНТА ============

    def _save_student(self):
        """Сохранение студента в БД."""
        last_name = self.ui.studentLastName.text().strip()
        first_name = self.ui.studentFirstName.text().strip()

        if not last_name:
            QMessageBox.warning(self, "Ошибка", "Введите фамилию")
            self.ui.studentLastName.setFocus()
            return False
        if not first_name:
            QMessageBox.warning(self, "Ошибка", "Введите имя")
            self.ui.studentFirstName.setFocus()
            return False

        middle_name = self.ui.studentMiddleName.text().strip() or None
        phone = self.ui.studentPhone.text().strip() or None
        email = self.ui.studentEmail.text().strip() or None

        group_id = self.ui.studentGroup.currentData()

        birth_date = self.ui.studentBirthDate.date()
        birth_str = birth_date.toString("yyyy-MM-dd") if birth_date.isValid() else None

        try:
            if self.item_id:  # Обновление
                db.update_student(
                    self.item_id,
                    last_name=last_name,
                    first_name=first_name,
                    middle_name=middle_name,
                    group_id=group_id,
                    phone=phone,
                    email=email,
                    birth_date=birth_str,
                )
            else:  # Добавление
                db.add_student(
                    last_name=last_name,
                    first_name=first_name,
                    middle_name=middle_name,
                    group_id=group_id,
                    phone=phone,
                    email=email,
                    birth_date=birth_str,
                )
            return True
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось сохранить студента:\n{e}")
            return False

    # ============ СОХРАНЕНИЕ ПРЕПОДАВАТЕЛЯ ============

    def _save_teacher(self):
        """Сохранение преподавателя в БД."""
        last_name = self.ui.teacherLastName.text().strip()
        first_name = self.ui.teacherFirstName.text().strip()

        if not last_name:
            QMessageBox.warning(self, "Ошибка", "Введите фамилию")
            self.ui.teacherLastName.setFocus()
            return False
        if not first_name:
            QMessageBox.warning(self, "Ошибка", "Введите имя")
            self.ui.teacherFirstName.setFocus()
            return False

        middle_name = self.ui.teacherMiddleName.text().strip() or None
        phone = self.ui.teacherPhone.text().strip() or None

        try:
            if self.item_id:  # Обновление
                db.update_teacher(
                    self.item_id,
                    last_name=last_name,
                    first_name=first_name,
                    middle_name=middle_name,
                    phone=phone,
                )
            else:  # Добавление
                db.add_teacher(
                    last_name=last_name,
                    first_name=first_name,
                    middle_name=middle_name,
                    phone=phone,
                )
            return True
        except Exception as e:
            QMessageBox.critical(
                self, "Ошибка", f"Не удалось сохранить преподавателя:\n{e}"
            )
            return False

    # ============ СОХРАНЕНИЕ ГРУППЫ ============

    def _save_group(self):
        """Сохранение группы в БД."""
        name = self.ui.groupName.text().strip()

        if not name:
            QMessageBox.warning(self, "Ошибка", "Введите название группы")
            self.ui.groupName.setFocus()
            return False

        spec_id = self.ui.groupSpecialty.currentData()
        admission_year = self.ui.groupAdmissionYear.value()
        graduation_year = self.ui.groupGraduationYear.value()

        try:
            if self.item_id:  # Обновление
                db.update_group(
                    self.item_id,
                    name=name,
                    spec_id=spec_id,
                    admission_year=admission_year,
                    graduation_year=graduation_year,
                )
            else:  # Добавление
                db.add_group(
                    name=name,
                    spec_id=spec_id,
                    admission_year=admission_year,
                    graduation_year=graduation_year,
                )
            return True
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось сохранить группу:\n{e}")
            return False


class MainWindow(QMainWindow):
    """Главное окно приложения."""

    def __init__(self, user_data):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.user = user_data

        self.update_status_bar()
        self.setup_permissions()
        self.setup_tables()
        self.load_initial_data()
        self.connect_signals()

    def update_status_bar(self):
        """Обновление статус-бара."""
        text = f"Пользователь: {self.user['name']} | Роль: {self.user['role']}"
        self.ui.statusBar.showMessage(text)

    def setup_permissions(self):
        """Настройка прав доступа по ролям."""

        role = self.user["role"]

        # =========================
        # АДМИНИСТРАТОР
        # =========================
        if role == "Администратор":

            # Полный доступ
            return

        # =========================
        # ПРЕПОДАВАТЕЛЬ
        # =========================
        elif role == "Преподаватель":

            # Скрываем управление пользователями
            self.ui.mainTabs.setTabVisible(0, False)  # Студенты
            self.ui.mainTabs.setTabVisible(1, False)  # Преподаватели
            self.ui.mainTabs.setTabVisible(2, False)  # Группы

            # Запрещаем удаление/редактирование
            self.ui.editBtn1.setEnabled(False)
            self.ui.deleteBtn1.setEnabled(False)

            self.ui.editBtn2.setEnabled(False)
            self.ui.deleteBtn2.setEnabled(False)

            self.ui.editBtn3.setEnabled(False)
            self.ui.deleteBtn3.setEnabled(False)

        # =========================
        # СТУДЕНТ
        # =========================
        elif role == "Студент":

            # Оставляем только журнал
            self.ui.mainTabs.setTabVisible(0, False)  # студенты
            self.ui.mainTabs.setTabVisible(1, False)  # преподаватели
            self.ui.mainTabs.setTabVisible(2, False)  # группы
            self.ui.mainTabs.setTabVisible(4, False)  # посещаемость
            self.ui.mainTabs.setTabVisible(5, False)  # отчёты

            # Запрещаем сохранение
            self.ui.saveJournalBtn.setEnabled(False)

            # Скрываем кнопки если есть
            self.ui.loadJournalBtn.setEnabled(True)
            # Запрещаем отчёты
            # если студенту не нужны
            # self.ui.mainTabs.setTabVisible(5, False)

            # Таблицы только для чтения
            self.ui.journalTable.setEditTriggers(
                QAbstractItemView.NoEditTriggers
            )

            self.ui.attendanceTable.setEditTriggers(
                QAbstractItemView.NoEditTriggers
            )

    def setup_tables(self):
        # Студенты
        students_header = self.ui.studentsTable.horizontalHeader()
        students_header.setStretchLastSection(True)  # Последний столбец растягивается
        students_header.setSectionResizeMode(
            QHeaderView.Stretch
        )  # Все столбцы растягиваются

        # Преподаватели
        teachers_header = self.ui.teachersTable.horizontalHeader()
        teachers_header.setStretchLastSection(True)
        teachers_header.setSectionResizeMode(QHeaderView.Stretch)

        # Группы
        groups_header = self.ui.groupsTable.horizontalHeader()
        groups_header.setStretchLastSection(True)
        groups_header.setSectionResizeMode(QHeaderView.Stretch)

    def connect_signals(self):
        """Подключение сигналов кнопок."""
        self.ui.studentSearchBtn.clicked.connect(self.search_students)
        self.ui.studentAddBtn.clicked.connect(self.add_student)
        self.ui.teacherSearchBtn.clicked.connect(self.search_teachers)
        self.ui.teacherAddBtn.clicked.connect(self.add_teacher)
        self.ui.groupSearchBtn.clicked.connect(self.search_groups)
        self.ui.groupAddBtn.clicked.connect(self.add_group)

        self.ui.editBtn1.clicked.connect(self.edit_student)
        self.ui.deleteBtn1.clicked.connect(self.delete_student)
        self.ui.editBtn2.clicked.connect(self.edit_teacher)
        self.ui.deleteBtn2.clicked.connect(self.delete_teacher)
        self.ui.editBtn3.clicked.connect(self.edit_group)
        self.ui.deleteBtn3.clicked.connect(self.delete_group)

        self.ui.loadJournalBtn.clicked.connect(self.load_journal)
        self.ui.saveJournalBtn.clicked.connect(self.save_journal)
        self.ui.loadAttBtn.clicked.connect(self.load_attendance)
        self.ui.saveAttBtn.clicked.connect(self.save_attendance)

        self.ui.reportBtn.clicked.connect(self.generate_report)
        self.ui.reportTypeBox.currentTextChanged.connect(self._on_report_type_changed)

        self.ui.exportBtn.clicked.connect(self.export_to_excel)

    def load_initial_data(self):
        """Загрузка начальных данных."""
        self.load_students()
        self.load_teachers()
        self.load_groups()
        self.load_filters()

    # ============ СТУДЕНТЫ ============

    def load_students(self):
        """Загрузка списка студентов."""
        students = db.get_students()
        self.ui.studentsTable.setRowCount(len(students))

        for row, student in enumerate(students):
            self._set_item(self.ui.studentsTable, row, 0, str(student["Id"]))
            self._set_item(self.ui.studentsTable, row, 1, student["фамилия"] or "")
            self._set_item(self.ui.studentsTable, row, 2, student["имя"] or "")
            self._set_item(self.ui.studentsTable, row, 3, student["отчество"] or "")
            self._set_item(self.ui.studentsTable, row, 4, student["Группа"] or "")
            self._set_item(self.ui.studentsTable, row, 5, student["телефон"] or "")
            self._set_item(self.ui.studentsTable, row, 6, student["email"] or "")

    def search_students(self):
        """Поиск студентов."""
        text = self.ui.studentSearch.text().strip().lower()
        for row in range(self.ui.studentsTable.rowCount()):
            match = not text
            for col in range(self.ui.studentsTable.columnCount()):
                item = self.ui.studentsTable.item(row, col)
                if item and text in item.text().lower():
                    match = True
                    break
            self.ui.studentsTable.setRowHidden(row, not match)

    def add_student(self):
        """Добавление студента."""
        dialog = EditDialog(mode="student")
        if dialog.exec() == QDialog.Accepted:
            self.load_students()
            self.load_filters()

    def edit_student(self):
        """Редактирование студента."""
        row = self.ui.studentsTable.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите студента")
            return

        student_id = int(self.ui.studentsTable.item(row, 0).text())
        # Получаем полные данные из БД
        students = db.get_students()
        student = next((s for s in students if s["Id"] == student_id), None)

        if not student:
            QMessageBox.critical(self, "Ошибка", "Студент не найден в базе")
            return

        edit_data = {
            "id": student_id,
            "фамилия": student["фамилия"],
            "имя": student["имя"],
            "отчество": student["отчество"],
            "группа_Id": student["группа_Id"],
            "телефон": student["телефон"],
            "email": student["email"],
            "дата_рождения": student["дата_рождения"],
        }

        dialog = EditDialog(mode="student", edit_data=edit_data)
        if dialog.exec() == QDialog.Accepted:
            self.load_students()
            self.load_filters()

    def delete_student(self):
        """Удаление студента."""
        row = self.ui.studentsTable.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите студента")
            return

        student_id = int(self.ui.studentsTable.item(row, 0).text())
        name = f"{self.ui.studentsTable.item(row, 1).text()} {self.ui.studentsTable.item(row, 2).text()}"

        reply = QMessageBox.question(
            self,
            "Подтверждение",
            f"Удалить студента «{name}»?\nЭта операция необратима.",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            try:
                db.delete_student(student_id)
                self.load_students()
                self.load_filters()
            except Exception as e:
                QMessageBox.critical(
                    self, "Ошибка", f"Не удалось удалить студента:\n{e}"
                )

    # ============ ПРЕПОДАВАТЕЛИ ============

    def load_teachers(self):
        """Загрузка списка преподавателей."""
        teachers = db.get_teachers()
        self.ui.teachersTable.setRowCount(len(teachers))

        for row, teacher in enumerate(teachers):
            self._set_item(self.ui.teachersTable, row, 0, str(teacher["Id"]))
            self._set_item(self.ui.teachersTable, row, 1, teacher["фамилия"] or "")
            self._set_item(self.ui.teachersTable, row, 2, teacher["имя"] or "")
            self._set_item(self.ui.teachersTable, row, 3, teacher["отчество"] or "")
            self._set_item(self.ui.teachersTable, row, 4, teacher["телефон"] or "")

    def search_teachers(self):
        """Поиск преподавателей."""
        text = self.ui.teacherSearch.text().strip().lower()
        for row in range(self.ui.teachersTable.rowCount()):
            match = not text
            for col in range(self.ui.teachersTable.columnCount()):
                item = self.ui.teachersTable.item(row, col)
                if item and text in item.text().lower():
                    match = True
                    break
            self.ui.teachersTable.setRowHidden(row, not match)

    def add_teacher(self):
        """Добавление преподавателя."""
        dialog = EditDialog(mode="teacher")
        if dialog.exec() == QDialog.Accepted:
            self.load_teachers()
            self.load_filters()

    def edit_teacher(self):
        """Редактирование преподавателя."""
        row = self.ui.teachersTable.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите преподавателя")
            return

        teacher_id = int(self.ui.teachersTable.item(row, 0).text())
        teachers = db.get_teachers()
        teacher = next((t for t in teachers if t["Id"] == teacher_id), None)

        if not teacher:
            QMessageBox.critical(self, "Ошибка", "Преподаватель не найден")
            return

        edit_data = {
            "id": teacher_id,
            "фамилия": teacher["фамилия"],
            "имя": teacher["имя"],
            "отчество": teacher["отчество"],
            "телефон": teacher["телефон"],
        }

        dialog = EditDialog(mode="teacher", edit_data=edit_data)
        if dialog.exec() == QDialog.Accepted:
            self.load_teachers()
            self.load_filters()

    def delete_teacher(self):
        """Удаление преподавателя."""
        row = self.ui.teachersTable.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите преподавателя")
            return

        teacher_id = int(self.ui.teachersTable.item(row, 0).text())
        name = f"{self.ui.teachersTable.item(row, 1).text()} {self.ui.teachersTable.item(row, 2).text()}"

        reply = QMessageBox.question(
            self,
            "Подтверждение",
            f"Удалить преподавателя «{name}»?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            try:
                db.delete_teacher(teacher_id)
                self.load_teachers()
                self.load_filters()
            except Exception as e:
                QMessageBox.critical(
                    self, "Ошибка", f"Не удалось удалить преподавателя:\n{e}"
                )

    # ============ ГРУППЫ ============

    def load_groups(self):
        """Загрузка списка групп."""
        groups = db.get_groups()
        self.ui.groupsTable.setRowCount(len(groups))

        for row, group in enumerate(groups):
            self._set_item(self.ui.groupsTable, row, 0, str(group["Id"]))
            self._set_item(self.ui.groupsTable, row, 1, group["название"] or "")
            self._set_item(self.ui.groupsTable, row, 2, group["Специальность"] or "")
            self._set_item(
                self.ui.groupsTable, row, 3, str(group["год_поступления"] or "")
            )
            self._set_item(self.ui.groupsTable, row, 4, str(group["год_выпуска"] or ""))

    def search_groups(self):
        """Поиск групп."""
        text = self.ui.groupSearch.text().strip().lower()
        for row in range(self.ui.groupsTable.rowCount()):
            match = not text
            for col in range(self.ui.groupsTable.columnCount()):
                item = self.ui.groupsTable.item(row, col)
                if item and text in item.text().lower():
                    match = True
                    break
            self.ui.groupsTable.setRowHidden(row, not match)

    def add_group(self):
        """Добавление группы."""
        dialog = EditDialog(mode="group")
        if dialog.exec() == QDialog.Accepted:
            self.load_groups()
            self.load_filters()

    def edit_group(self):
        """Редактирование группы."""
        row = self.ui.groupsTable.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите группу")
            return

        group_id = int(self.ui.groupsTable.item(row, 0).text())
        groups = db.get_groups()
        group = next((g for g in groups if g["Id"] == group_id), None)

        if not group:
            QMessageBox.critical(self, "Ошибка", "Группа не найдена")
            return

        edit_data = {
            "id": group_id,
            "название": group["название"],
            "специальность_Id": group["специальность_Id"],
            "год_поступления": group["год_поступления"],
            "год_выпуска": group["год_выпуска"],
        }

        dialog = EditDialog(mode="group", edit_data=edit_data)
        if dialog.exec() == QDialog.Accepted:
            self.load_groups()
            self.load_filters()

    def delete_group(self):
        """Удаление группы."""
        row = self.ui.groupsTable.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите группу")
            return

        group_id = int(self.ui.groupsTable.item(row, 0).text())
        group_name = self.ui.groupsTable.item(row, 1).text()

        reply = QMessageBox.question(
            self,
            "Подтверждение",
            f"Удалить группу «{group_name}»?\nСтуденты в этой группе останутся без группы.",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            try:
                db.delete_group(group_id)
                self.load_groups()
                self.load_filters()
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось удалить группу:\n{e}")

    # ============ ЖУРНАЛ И ПОСЕЩАЕМОСТЬ ============

    def load_filters(self):
        """Загрузка фильтров."""
        groups = db.get_groups()
        disciplines = db.get_disciplines()

        self.ui.journalGroupBox.clear()
        self.ui.journalDisciplineBox.clear()
        self.ui.journalGroupBox.addItem("Все группы")
        self.ui.journalDisciplineBox.addItem("Все дисциплины")

        for group in groups:
            self.ui.journalGroupBox.addItem(
                group["название"] or f"Группа {group['Id']}", group["Id"]
            )
        for discipline in disciplines:
            self.ui.journalDisciplineBox.addItem(
                discipline["название"], discipline["Id"]
            )

        self.ui.attGroupBox.clear()
        self.ui.attDisciplineBox.clear()
        self.ui.attGroupBox.addItem("Все группы")
        self.ui.attDisciplineBox.addItem("Все дисциплины")

        for group in groups:
            self.ui.attGroupBox.addItem(
                group["название"] or f"Группа {group['Id']}", group["Id"]
            )
        for discipline in disciplines:
            self.ui.attDisciplineBox.addItem(discipline["название"], discipline["Id"])

        # Загрузка для отчётов
        self.ui.reportGroupBox.clear()

        # В зависимости от типа отчёта — группы или студенты
        report_type = self.ui.reportTypeBox.currentText()

        if report_type == "Сводка по студенту":
            students = db.get_students()
            for student in students:
                fio = f"{student['фамилия']} {student['имя']}"
                self.ui.reportGroupBox.addItem(fio, student["Id"])
        else:
            self.ui.reportGroupBox.addItem("— выберите —", 0)
            for group in groups:
                self.ui.reportGroupBox.addItem(
                    group["название"] or f"Группа {group['Id']}", group["Id"]
                )

    # ============ ЖУРНАЛ ============

    def load_journal(self):
        """Загрузка журнала с фильтрами."""
        student_id = None

        if self.user["role"] == "Студент":
            student_id = self.user.get("student_id")
        group_id = self.ui.journalGroupBox.currentData()
        discipline_id = self.ui.journalDisciplineBox.currentData()
        date_from = self.ui.journalDateFrom.date().toString("yyyy-MM-dd")
        date_to = self.ui.journalDateTo.date().toString("yyyy-MM-dd")

        if group_id == 0 or group_id is None:
            group_id = None
        if discipline_id == 0 or discipline_id is None:
            discipline_id = None

        records = db.get_journal_records(
            group_id,
            discipline_id,
            date_from,
            date_to,
            student_id
        )
        # 7 колонок — без студента
        self.ui.journalTable.setColumnCount(7)
        self.ui.journalTable.setHorizontalHeaderLabels(
            [
                "ID",
                "Дата",
                "Группа",
                "Дисциплина",
                "Преподаватель",
                "Посещение",
                "Оценка",
            ]
        )

        self.ui.journalTable.setRowCount(len(records))

        for row, rec in enumerate(records):
            self._set_item(self.ui.journalTable, row, 0, str(rec["Id"]))
            self._set_item(self.ui.journalTable, row, 1, rec["дата"] or "")
            self._set_item(self.ui.journalTable, row, 2, rec["Группа"] or "")
            self._set_item(self.ui.journalTable, row, 3, rec["Дисциплина"] or "")
            self._set_item(self.ui.journalTable, row, 4, rec["Преподаватель"] or "")
            self._set_item(self.ui.journalTable, row, 5, rec["статус"] or "")
            self._set_item(self.ui.journalTable, row, 6, str(rec["оценка"] or ""))

            # Растягиваем столбцы
        journal_header = self.ui.journalTable.horizontalHeader()
        journal_header.setStretchLastSection(True)
        journal_header.setSectionResizeMode(QHeaderView.Stretch)

        self.ui.journalTable.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.ui.journalTable.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.ui.journalTable.setAlternatingRowColors(True)
        self.ui.journalTable.setShowGrid(False)

    def save_journal(self):
        """Сохранение изменений в журнале."""
        # Заглушка — будет в следующей итерации
        QMessageBox.information(
            self, "Инфо", "Журнал загружен. Редактирование ячеек будет добавлено позже."
        )

    # ============ ПОСЕЩАЕМОСТЬ ============

    def load_attendance(self):
        """Загрузка посещаемости с фильтрами."""
        group_id = self.ui.attGroupBox.currentData()
        discipline_id = self.ui.attDisciplineBox.currentData()
        date = self.ui.attDate.date().toString("yyyy-MM-dd")

        # Для фильтров: 0 или None = "Все"
        if group_id == 0:
            group_id = None
        if discipline_id == 0:
            discipline_id = None

        # Загружаем данные
        records = db.get_attendance(group_id, discipline_id, date)

        if not records:
            QMessageBox.information(self, "Инфо", "Нет данных за выбранную дату")
            self.ui.attendanceTable.setRowCount(0)
            self.ui.attendanceTable.setColumnCount(0)
            return

        from PySide6.QtWidgets import QComboBox

        # Если выбрана конкретная группа — показываем студентов с комбобоксами
        if group_id:
            self.ui.attendanceTable.setColumnCount(3)
            self.ui.attendanceTable.setHorizontalHeaderLabels(
                ["Студент", "Статус", "Оценка"]
            )

            self.ui.attendanceTable.setRowCount(len(records))

            for row, rec in enumerate(records):
                # ФИО студента
                self._set_item(self.ui.attendanceTable, row, 0, rec["ФИО"])

                # Статус — выпадающий список
                combo = QComboBox()
                combo.addItems(["", "был", "не был", "опоздал", "уважительная причина"])
                combo.setStyleSheet("""
                    QComboBox {
                        padding: 2px 6px;
                        border: 1px solid #b9d9f2;
                        border-radius: 4px;
                        font-size: 12px;
                        min-height: 20px;
                        max-height: 24px;
                    }
                    QComboBox::drop-down { width: 16px; }
                """)
                current_status = rec["статус"] or ""
                index = combo.findText(current_status)
                if index >= 0:
                    combo.setCurrentIndex(index)
                self.ui.attendanceTable.setCellWidget(row, 1, combo)

                # Оценка — выпадающий список
                grade_combo = QComboBox()
                grade_combo.addItems(["", "2", "3", "4", "5"])
                grade_combo.setStyleSheet("""
                    QComboBox {
                        padding: 2px 6px;
                        border: 1px solid #b9d9f2;
                        border-radius: 4px;
                        font-size: 12px;
                        min-height: 20px;
                        max-height: 24px;
                    }
                    QComboBox::drop-down { width: 16px; }
                """)
                current_grade = str(rec["оценка"] or "")
                index = grade_combo.findText(current_grade)
                if index >= 0:
                    grade_combo.setCurrentIndex(index)
                self.ui.attendanceTable.setCellWidget(row, 2, grade_combo)

                # Сохраняем record_id и student_id в UserRole первого столбца
                item_first = self.ui.attendanceTable.item(row, 0)
                if item_first:
                    item_first.setData(
                        Qt.UserRole,
                        {
                            "record_id": rec["record_id"],
                            "student_id": rec["студент_Id"],
                        },
                    )

        # Если "Все группы" — показываем сводную таблицу
        else:
            self.ui.attendanceTable.setColumnCount(4)
            self.ui.attendanceTable.setHorizontalHeaderLabels(
                ["Группа", "Дисциплина", "Статус", "Оценка"]
            )

            self.ui.attendanceTable.setRowCount(len(records))

            for row, rec in enumerate(records):
                self._set_item(self.ui.attendanceTable, row, 0, rec["Группа"] or "")
                self._set_item(self.ui.attendanceTable, row, 1, rec["Дисциплина"] or "")
                self._set_item(self.ui.attendanceTable, row, 2, rec["статус"] or "")
                self._set_item(
                    self.ui.attendanceTable, row, 3, str(rec["оценка"] or "")
                )

        # Общие настройки таблицы
        self.ui.attendanceTable.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.ui.attendanceTable.setAlternatingRowColors(True)
        self.ui.attendanceTable.setShowGrid(False)

        # Растягиваем столбцы
        header = self.ui.attendanceTable.horizontalHeader()
        header.setStretchLastSection(True)
        header.setSectionResizeMode(QHeaderView.Stretch)

        # Высота строк для комбобоксов
        if group_id:
            for row in range(self.ui.attendanceTable.rowCount()):
                self.ui.attendanceTable.setRowHeight(row, 28)

    def save_attendance(self):
        """Сохранение посещаемости."""
        if self.user["role"] == "Студент":
            QMessageBox.warning(
                self,
                "Ошибка",
                "У вас нет прав для изменения посещаемости"
            )
            return
        group_id = self.ui.attGroupBox.currentData()
        discipline_id = self.ui.attDisciplineBox.currentData()
        date = self.ui.attDate.date().toString("yyyy-MM-dd")

        if group_id == 0:
            group_id = None
        if discipline_id == 0:
            discipline_id = None

        # Сохранять можно только для конкретной группы
        if not group_id:
            QMessageBox.warning(
                self, "Ошибка", "Для сохранения выберите конкретную группу"
            )
            return

        if not discipline_id:
            QMessageBox.warning(
                self, "Ошибка", "Для сохранения выберите конкретную дисциплину"
            )
            return

        # Если админ — берём первого преподавателя из БД
        teacher_id = self.user.get("teacher_id", None)
        if not teacher_id:
            teachers = db.get_teachers()
            if teachers:
                teacher_id = teachers[0]["Id"]
            else:
                QMessageBox.warning(
                    self,
                    "Ошибка",
                    "В базе нет преподавателей. Добавьте хотя бы одного.",
                )
                return

        try:
            for row in range(self.ui.attendanceTable.rowCount()):
                # Получаем данные из UserRole первого столбца
                item = self.ui.attendanceTable.item(row, 0)
                if not item:
                    continue

                data = item.data(Qt.UserRole)
                if not data:
                    continue

                record_id = data.get("record_id")
                student_id = data.get("student_id")

                # Получаем статус
                combo = self.ui.attendanceTable.cellWidget(row, 1)
                status = combo.currentText() if combo else ""

                # Получаем оценку
                grade_combo = self.ui.attendanceTable.cellWidget(row, 2)
                grade_text = grade_combo.currentText() if grade_combo else ""
                grade = int(grade_text) if grade_text else None

                if student_id and status:
                    new_record_id = db.save_attendance_record(
                        record_id=record_id,
                        group_id=group_id,
                        student_id=student_id,
                        teacher_id=teacher_id,
                        discipline_id=discipline_id,
                        date=date,
                        status=status,
                        grade=grade,
                    )
                    # Обновляем record_id в UserRole для новых записей
                    if not record_id and new_record_id:
                        item.setData(
                            Qt.UserRole,
                            {
                                "record_id": new_record_id,
                                "student_id": student_id,
                            },
                        )

            QMessageBox.information(self, "Успех", "Посещаемость сохранена")
            # Не перезагружаем — данные уже в таблице, просто обновляем record_id

        except Exception as e:
            QMessageBox.critical(
                self, "Ошибка", f"Не удалось сохранить посещаемость:\n{e}"
            )

    # ============ ОТЧЁТЫ ============
    def _on_report_type_changed(self, text):
        """Обновление комбобокса при смене типа отчёта."""
        self.ui.reportGroupBox.clear()

        if text == "Сводка по студенту":
            students = db.get_students()
            for student in students:
                fio = f"{student['фамилия']} {student['имя']}"
                self.ui.reportGroupBox.addItem(fio, student["Id"])
        else:
            groups = db.get_groups()
            self.ui.reportGroupBox.addItem("— выберите —", 0)
            for group in groups:
                self.ui.reportGroupBox.addItem(
                    group["название"] or f"Группа {group['Id']}", group["Id"]
                )

    def generate_report(self):
        """Формирование отчёта по выбранным параметрам."""
        report_type = self.ui.reportTypeBox.currentText()
        date_from = self.ui.reportDateFrom.date().toString("yyyy-MM-dd")
        date_to = self.ui.reportDateTo.date().toString("yyyy-MM-dd")

        # Очищаем предыдущий отчёт
        self.ui.reportTable.setRowCount(0)
        self.ui.reportSummary.clear()

        if report_type == "Успеваемость по группе":
            self._report_grades(date_from, date_to)
        elif report_type == "Посещаемость по группе":
            self._report_attendance(date_from, date_to)
        elif report_type == "Сводка по студенту":
            self._report_student(date_from, date_to)

    def _report_grades(self, date_from, date_to):
        """Отчёт: успеваемость по группе."""
        group_id = self.ui.reportGroupBox.currentData()

        if not group_id or group_id == 0:
            QMessageBox.warning(self, "Ошибка", "Выберите группу")
            return

        records = db.report_grades_by_group(group_id, date_from, date_to)

        if not records:
            QMessageBox.information(self, "Инфо", "Нет данных за выбранный период")
            return

        # Таблица
        self.ui.reportTable.setColumnCount(5)
        self.ui.reportTable.setHorizontalHeaderLabels(
            ["Студент", "Средний балл", "Кол-во оценок", "Макс.", "Мин."]
        )

        self.ui.reportTable.setRowCount(len(records))

        for row, rec in enumerate(records):
            fio = f"{rec['фамилия']} {rec['имя']}"
            self._set_item(self.ui.reportTable, row, 0, fio)
            self._set_item(
                self.ui.reportTable,
                row,
                1,
                f"{rec['средний_балл']:.2f}" if rec["средний_балл"] else "—",
            )
            self._set_item(self.ui.reportTable, row, 2, str(rec["кол_оценок"]))
            self._set_item(self.ui.reportTable, row, 3, str(rec["макс_балл"] or "—"))
            self._set_item(self.ui.reportTable, row, 4, str(rec["мин_балл"] or "—"))

        # Растягиваем столбцы
        header = self.ui.reportTable.horizontalHeader()
        header.setStretchLastSection(True)
        header.setSectionResizeMode(QHeaderView.Stretch)

        # Сводка
        avg_all = (
            sum(r["средний_балл"] or 0 for r in records) / len(records)
            if records
            else 0
        )
        total_grades = sum(r["кол_оценок"] for r in records)

        self.ui.reportSummary.setText(
            f"📊 Сводка по группе\n"
            f"├ Студентов: {len(records)}\n"
            f"├ Средний балл по группе: {avg_all:.2f}\n"
            f"└ Всего оценок: {total_grades}"
        )

    def _report_attendance(self, date_from, date_to):
        """Отчёт: посещаемость по группе."""
        group_id = self.ui.reportGroupBox.currentData()

        if not group_id or group_id == 0:
            QMessageBox.warning(self, "Ошибка", "Выберите группу")
            return

        records = db.report_attendance_by_group(group_id, date_from, date_to)

        if not records:
            QMessageBox.information(self, "Инфо", "Нет данных за выбранный период")
            return

        # Таблица
        self.ui.reportTable.setColumnCount(5)
        self.ui.reportTable.setHorizontalHeaderLabels(
            ["Студент", "Всего занятий", "Был", "Не был", "Опоздал"]
        )

        self.ui.reportTable.setRowCount(len(records))

        total_present = 0
        total_absent = 0

        for row, rec in enumerate(records):
            fio = f"{rec['фамилия']} {rec['имя']}"
            self._set_item(self.ui.reportTable, row, 0, fio)
            self._set_item(self.ui.reportTable, row, 1, str(rec["всего_занятий"] or 0))
            self._set_item(self.ui.reportTable, row, 2, str(rec["был"] or 0))
            self._set_item(self.ui.reportTable, row, 3, str(rec["не_был"] or 0))
            self._set_item(self.ui.reportTable, row, 4, str(rec["опоздал"] or 0))

            total_present += rec["был"] or 0
            total_absent += rec["не_был"] or 0

        # Растягиваем столбцы
        header = self.ui.reportTable.horizontalHeader()
        header.setStretchLastSection(True)
        header.setSectionResizeMode(QHeaderView.Stretch)

        # Сводка
        total = total_present + total_absent
        percent = (total_present / total * 100) if total > 0 else 0

        self.ui.reportSummary.setText(
            f"📋 Посещаемость по группе\n"
            f"├ Студентов: {len(records)}\n"
            f"├ Присутствовали: {total_present} раз\n"
            f"├ Отсутствовали: {total_absent} раз\n"
            f"└ Процент посещения: {percent:.1f}%"
        )

    def _report_student(self, date_from, date_to):
        """Отчёт: сводка по конкретному студенту."""
        # Получаем ID студента из комбобокса
        student_id = self.ui.reportGroupBox.currentData()

        if not student_id or student_id == 0:
            QMessageBox.warning(self, "Ошибка", "Выберите студента")
            return

        records = db.report_student_summary(student_id, date_from, date_to)

        if not records:
            QMessageBox.information(self, "Инфо", "Нет данных за выбранный период")
            return

        # Получаем имя студента
        student_name = self.ui.reportGroupBox.currentText()

        # Таблица
        self.ui.reportTable.setColumnCount(5)
        self.ui.reportTable.setHorizontalHeaderLabels(
            ["Дата", "Дисциплина", "Статус", "Оценка", "Преподаватель"]
        )

        self.ui.reportTable.setRowCount(len(records))

        grades = []

        for row, rec in enumerate(records):
            self._set_item(self.ui.reportTable, row, 0, rec["дата"] or "")
            self._set_item(self.ui.reportTable, row, 1, rec["дисциплина"] or "")
            self._set_item(self.ui.reportTable, row, 2, rec["статус"] or "")
            self._set_item(self.ui.reportTable, row, 3, str(rec["оценка"] or ""))
            self._set_item(self.ui.reportTable, row, 4, rec["преподаватель"] or "")

            if rec["оценка"]:
                grades.append(rec["оценка"])

        # Растягиваем столбцы
        header = self.ui.reportTable.horizontalHeader()
        header.setStretchLastSection(True)
        header.setSectionResizeMode(QHeaderView.Stretch)

        # Сводка
        avg_grade = sum(grades) / len(grades) if grades else 0

        self.ui.reportSummary.setText(
            f"🎓 Сводка по студенту: {student_name}\n"
            f"├ Всего записей: {len(records)}\n"
            f"├ Средний балл: {avg_grade:.2f}\n"
            f"└ Оценок: {len(grades)}"
        )

    # ============ ВСПОМОГАТЕЛЬНЫЕ МЕТОДЫ ============

    def _set_item(self, table, row, col, text):
        """Установка значения в ячейку таблицы."""
        item = QTableWidgetItem(text)
        item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        table.setItem(row, col, item)

    # ============ ОТЧЁТЫ ============

    def export_to_excel(self):
        """Экспорт отчёта в Excel."""

        if self.ui.reportTable.rowCount() == 0:
            QMessageBox.warning(self, "Ошибка", "Сначала сформируйте отчёт")
            return

        # Выбор файла
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Сохранить отчёт",
            f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
            "Excel Files (*.xlsx)"
        )

        if not file_path:
            return

        try:
            import openpyxl
            from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
            from openpyxl.utils import get_column_letter

            # Создание книги
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = "Отчёт"

            # Название отчёта
            report_type = self.ui.reportTypeBox.currentText()

            date_from = self.ui.reportDateFrom.date().toString("dd.MM.yyyy")
            date_to = self.ui.reportDateTo.date().toString("dd.MM.yyyy")

            columns_count = self.ui.reportTable.columnCount()

            # Заголовок
            ws.merge_cells(
                start_row=1,
                start_column=1,
                end_row=1,
                end_column=columns_count
            )

            title_cell = ws.cell(row=1, column=1)

            title_cell.value = f"{report_type} ({date_from} - {date_to})"

            title_cell.font = Font(
                bold=True,
                size=14
            )

            title_cell.alignment = Alignment(
                horizontal="center"
            )

            # Стили
            header_fill = PatternFill(
                start_color="D9EAF7",
                end_color="D9EAF7",
                fill_type="solid"
            )

            header_font = Font(
                bold=True
            )

            thin = Side(
                border_style="thin",
                color="CCCCCC"
            )

            border = Border(
                left=thin,
                right=thin,
                top=thin,
                bottom=thin
            )

            # Заголовки таблицы
            for col in range(columns_count):

                header_item = self.ui.reportTable.horizontalHeaderItem(col)

                text = header_item.text() if header_item else ""

                cell = ws.cell(
                    row=3,
                    column=col + 1
                )

                cell.value = text
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = Alignment(horizontal="center")
                cell.border = border

            # Данные
            for row in range(self.ui.reportTable.rowCount()):

                for col in range(columns_count):

                    item = self.ui.reportTable.item(row, col)

                    value = item.text() if item else ""

                    cell = ws.cell(
                        row=row + 4,
                        column=col + 1
                    )

                    cell.value = value
                    cell.border = border

            # Автоширина столбцов
            for col in range(1, columns_count + 1):

                max_length = 0

                column_letter = get_column_letter(col)

                for cell in ws[column_letter]:

                    try:
                        if cell.value:
                            max_length = max(
                                max_length,
                                len(str(cell.value))
                            )
                    except:
                        pass

                adjusted_width = max_length + 4

                ws.column_dimensions[column_letter].width = adjusted_width

            # Сводка
            summary = self.ui.reportSummary.toPlainText()

            if summary:

                summary_row = self.ui.reportTable.rowCount() + 6

                ws.cell(
                    row=summary_row,
                    column=1
                ).value = "Сводка"

                ws.cell(
                    row=summary_row,
                    column=1
                ).font = Font(bold=True)

                ws.cell(
                    row=summary_row + 1,
                    column=1
                ).value = summary

            # Сохранение
            wb.save(file_path)

            QMessageBox.information(
                self,
                "Успех",
                f"Отчёт успешно сохранён:\n{file_path}"
            )

        except ImportError:
            QMessageBox.critical(
                self,
                "Ошибка",
                "Не установлен openpyxl\n\nУстановите:\npip install openpyxl"
            )

        except Exception as e:
            QMessageBox.critical(
                self,
                "Ошибка",
                f"Не удалось сохранить Excel:\n{e}"
            )


def main():
    """Запуск приложения."""
    app = QApplication(sys.argv)

    try:
        db.connect()
    except FileNotFoundError as e:
        QMessageBox.critical(None, "Ошибка", str(e))
        sys.exit(1)

    login = LoginDialog()
    if login.exec() == QDialog.Accepted:
        user_data = login.get_user_data()
        print(f"Вход выполнен: {user_data['name']} ({user_data['role']})")

        window = MainWindow(user_data)
        window.show()
        sys.exit(app.exec())

    db.disconnect()




if __name__ == "__main__":
    main()
