"""
Модуль для работы с базой данных SQLite.
"""

import os
import sqlite3


class Database:
    """Класс для работы с базой данных."""

    def __init__(self, db_path="курсовая.db"):
        """
        Инициализация подключения к БД.

        Args:
            db_path (str): Путь к файлу базы данных
        """
        self.db_path = db_path
        self.connection = None
        self.cursor = None

    def connect(self):
        """Подключение к базе данных."""
        if not os.path.exists(self.db_path):
            raise FileNotFoundError(f"База данных не найдена: {self.db_path}")

        self.connection = sqlite3.connect(self.db_path)
        self.connection.row_factory = sqlite3.Row
        self.cursor = self.connection.cursor()
        print(f"Подключено к БД: {self.db_path}")

    def disconnect(self):
        """Закрытие подключения."""
        if self.connection:
            self.connection.close()
            print("Отключено от БД")

    def check_user(self, login, password):
        """
        Проверка пользователя в БД.

        Args:
            login (str): Логин
            password (str): Пароль

        Returns:
            dict or None: Данные пользователя или None
        """
        query = """
            SELECT
                Id_пользователя_РК,
                логин,
                роль,
                Id_студента_FK,
                Id_преподавателя_FK
            FROM Пользователь
            WHERE логин = ? AND пароль = ?
        """

        self.cursor.execute(query, (login, password))
        result = self.cursor.fetchone()

        if not result:
            return None

        # Получаем имя в зависимости от роли
        name = "Администратор"

        if result["роль"] == "Студент" and result["Id_студента_FK"]:
            self.cursor.execute(
                "SELECT фамилия, имя FROM Студент WHERE Id_студента_РК = ?",
                (result["Id_студента_FK"],),
            )
            student = self.cursor.fetchone()
            if student:
                name = f"{student['фамилия']} {student['имя']}"

        elif result["роль"] == "Преподаватель" and result["Id_преподавателя_FK"]:
            self.cursor.execute(
                "SELECT фамилия, имя FROM Преподаватель WHERE Id_Преподавателя_РК = ?",
                (result["Id_преподавателя_FK"],),
            )
            teacher = self.cursor.fetchone()
            if teacher:
                name = f"{teacher['фамилия']} {teacher['имя']}"

        return {
            "id": result["Id_пользователя_РК"],
            "login": result["логин"],
            "role": result["роль"],
            "name": name,
            "student_id": result["Id_студента_FK"],
            "teacher_id": result["Id_преподавателя_FK"],
        }

    def get_students(self):
        """Получить список всех студентов с группами."""
        query = """
            SELECT
                Студент.Id_студента_РК as Id,
                Студент.фамилия,
                Студент.имя,
                Студент.отчество,
                Студент.дата_рождения,
                Студент.телефон,
                Студент.эл_почта as email,
                Группа.Id_группы_РК as группа_Id,
                Группа.названия as Группа
            FROM Студент
            LEFT JOIN Группа ON Студент.Id_группы_FK = Группа.Id_группы_РК
            ORDER BY Студент.фамилия, Студент.имя
        """
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def get_groups(self):
        """Получить список групп со специальностями."""
        query = """
            SELECT
                Группа.Id_группы_РК as Id,
                Группа.названия as название,
                Группа.год_поступления,
                Группа.год_выпуска,
                Специальность.Id_Специальности_РК as специальность_Id,
                Специальность.Название as Специальность
            FROM Группа
            LEFT JOIN Специальность ON Группа.Id_специальности = Специальность.Id_Специальности_РК
            ORDER BY Группа.названия
        """
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def get_teachers(self):
        """Получить список преподавателей."""
        query = """
            SELECT
                Id_Преподавателя_РК as Id,
                фамилия,
                имя,
                отчество,
                телефон
            FROM Преподаватель
            ORDER BY фамилия, имя
        """
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def get_disciplines(self):
        """Получить список дисциплин."""
        query = """
            SELECT
                Id_Дисциплины_РК as Id,
                Название as название,
                описание
            FROM Дисциплина
            ORDER BY Название
        """
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def get_specialties(self):
        """Получить список специальностей."""
        query = """
            SELECT
                Id_Специальности_РК as Id,
                Код_специальности as Код,
                Название as название
            FROM Специальность
            ORDER BY Название
        """
        self.cursor.execute(query)
        return self.cursor.fetchall()

    # В класс Database добавить:

    # ============ СТУДЕНТЫ ============

    def add_student(
        self,
        last_name,
        first_name,
        middle_name=None,
        group_id=None,
        phone=None,
        email=None,
        birth_date=None,
    ):
        """Добавление студента."""
        query = """
            INSERT INTO Студент
            (фамилия, имя, отчество, Id_группы_FK, телефон, эл_почта, дата_рождения)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        self.cursor.execute(
            query,
            (last_name, first_name, middle_name, group_id, phone, email, birth_date),
        )
        self.connection.commit()

    def update_student(
        self,
        student_id,
        last_name,
        first_name,
        middle_name=None,
        group_id=None,
        phone=None,
        email=None,
        birth_date=None,
    ):
        """Обновление данных студента."""
        query = """
            UPDATE Студент SET
                фамилия = ?,
                имя = ?,
                отчество = ?,
                Id_группы_FK = ?,
                телефон = ?,
                эл_почта = ?,
                дата_рождения = ?
            WHERE Id_студента_РК = ?
        """
        self.cursor.execute(
            query,
            (
                last_name,
                first_name,
                middle_name,
                group_id,
                phone,
                email,
                birth_date,
                student_id,
            ),
        )
        self.connection.commit()

    def delete_student(self, student_id):
        """Удаление студента."""
        self.cursor.execute(
            "DELETE FROM Студент WHERE Id_студента_РК = ?", (student_id,)
        )
        self.connection.commit()

    # ============ ПРЕПОДАВАТЕЛИ ============

    def add_teacher(self, last_name, first_name, middle_name=None, phone=None):
        """Добавление преподавателя."""
        query = """
            INSERT INTO Преподаватель (фамилия, имя, отчество, телефон)
            VALUES (?, ?, ?, ?)
        """
        self.cursor.execute(query, (last_name, first_name, middle_name, phone))
        self.connection.commit()

    def update_teacher(
        self, teacher_id, last_name, first_name, middle_name=None, phone=None
    ):
        """Обновление данных преподавателя."""
        query = """
            UPDATE Преподаватель SET
                фамилия = ?,
                имя = ?,
                отчество = ?,
                телефон = ?
            WHERE Id_Преподавателя_РК = ?
        """
        self.cursor.execute(
            query, (last_name, first_name, middle_name, phone, teacher_id)
        )
        self.connection.commit()

    def delete_teacher(self, teacher_id):
        """Удаление преподавателя."""
        self.cursor.execute(
            "DELETE FROM Преподаватель WHERE Id_Преподавателя_РК = ?", (teacher_id,)
        )
        self.connection.commit()

    # ============ ГРУППЫ ============

    def add_group(self, name, spec_id=None, admission_year=None, graduation_year=None):
        """Добавление группы."""
        query = """
            INSERT INTO Группа (названия, Id_специальности, год_поступления, год_выпуска)
            VALUES (?, ?, ?, ?)
        """
        self.cursor.execute(query, (name, spec_id, admission_year, graduation_year))
        self.connection.commit()

    def update_group(
        self, group_id, name, spec_id=None, admission_year=None, graduation_year=None
    ):
        """Обновление данных группы."""
        query = """
            UPDATE Группа SET
                названия = ?,
                Id_специальности = ?,
                год_поступления = ?,
                год_выпуска = ?
            WHERE Id_группы_РК = ?
        """
        self.cursor.execute(
            query, (name, spec_id, admission_year, graduation_year, group_id)
        )
        self.connection.commit()

    def delete_group(self, group_id):
        """Удаление группы."""
        self.cursor.execute("DELETE FROM Группа WHERE Id_группы_РК = ?", (group_id,))
        self.connection.commit()

    def get_journal(
        self, group_id=None, discipline_id=None, date_from=None, date_to=None
    ):
        """
        Получить записи журнала с фильтрами.
        """
        query = """
            SELECT
                Журнал.Id_Журнала_РК as Id,
                Журнал.Дата_занятия as дата,
                Журнал.Статус_посещения as статус,
                Журнал.Оценка as оценка,
                Журнал.Тип_работы as тип_работы,
                Группа.Id_группы_РК as группа_Id,
                Группа.названия as Группа,
                Преподаватель.Id_Преподавателя_РК as преподаватель_Id,
                Преподаватель.фамилия || ' ' || Преподаватель.имя as Преподаватель,
                Дисциплина.Id_Дисциплины_РК as дисциплина_Id,
                Дисциплина.Название as Дисциплина
            FROM Журнал
            LEFT JOIN Группа ON Журнал.Id_Группы_FK = Группа.Id_группы_РК
            LEFT JOIN Преподаватель ON Журнал.Id_Преподаватели_FK = Преподаватель.Id_Преподавателя_РК
            LEFT JOIN Дисциплина ON Журнал.Id_Дисциплина_FK = Дисциплина.Id_Дисциплины_РК
            WHERE 1=1
        """
        params = []

        if group_id:
            query += " AND Журнал.Id_Группы_FK = ?"
            params.append(group_id)
        if discipline_id:
            query += " AND Журнал.Id_Дисциплина_FK = ?"
            params.append(discipline_id)
        if date_from:
            query += " AND Журнал.Дата_занятия >= ?"
            params.append(date_from)
        if date_to:
            query += " AND Журнал.Дата_занятия <= ?"
            params.append(date_to)

        query += " ORDER BY Журнал.Дата_занятия DESC"

        self.cursor.execute(query, params)
        return self.cursor.fetchall()

        # ============ ЖУРНАЛ ============

    def get_journal_records(
        self,
        group_id=None,
        discipline_id=None,
        date_from=None,
        date_to=None,
        student_id=None,
    ):
        """
        Получить записи журнала с фильтрами.
        """

        query = """
            SELECT
                Журнал.Id_Журнала_РК as Id,
                Журнал.Дата_занятия as дата,
                Журнал.Статус_посещения as статус,
                Журнал.Оценка as оценка,
                Журнал.Тип_работы as тип_работы,
                Группа.Id_группы_РК as группа_Id,
                Группа.названия as Группа,
                Дисциплина.Id_Дисциплины_РК as дисциплина_Id,
                Дисциплина.Название as Дисциплина,
                Преподаватель.Id_Преподавателя_РК as преподаватель_Id,
                Преподаватель.фамилия || ' ' || Преподаватель.имя as Преподаватель
            FROM Журнал
            LEFT JOIN Группа
                ON Журнал.Id_Группы_FK = Группа.Id_группы_РК
            LEFT JOIN Дисциплина
                ON Журнал.Id_Дисциплина_FK = Дисциплина.Id_Дисциплины_РК
            LEFT JOIN Преподаватель
                ON Журнал.Id_Преподаватели_FK = Преподаватель.Id_Преподавателя_РК
            WHERE 1=1
        """

        params = []

        # Фильтр по студенту
        if student_id:
            query += " AND Журнал.Id_студента_FK = ?"
            params.append(student_id)

        # Фильтр по группе
        if group_id:
            query += " AND Журнал.Id_Группы_FK = ?"
            params.append(group_id)

        # Фильтр по дисциплине
        if discipline_id:
            query += " AND Журнал.Id_Дисциплина_FK = ?"
            params.append(discipline_id)

        # Фильтр по дате ОТ
        if date_from:
            query += " AND Журнал.Дата_занятия >= ?"
            params.append(date_from)

        # Фильтр по дате ДО
        if date_to:
            query += " AND Журнал.Дата_занятия <= ?"
            params.append(date_to)

        query += " ORDER BY Журнал.Дата_занятия DESC"

        self.cursor.execute(query, params)

        return self.cursor.fetchall()

    def add_journal_record(
        self,
        group_id,
        teacher_id,
        discipline_id,
        date,
        status,
        grade=None,
        work_type=None,
    ):
        """Добавление записи в журнал."""
        query = """
            INSERT INTO Журнал
            (Id_Группы_FK, Id_Преподаватели_FK, Id_Дисциплина_FK,
             Дата_занятия, Статус_посещения, Оценка, Тип_работы)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        self.cursor.execute(
            query,
            (group_id, teacher_id, discipline_id, date, status, grade, work_type),
        )
        self.connection.commit()

    def update_journal_grade(self, record_id, grade):
        """Обновление оценки в журнале."""
        query = "UPDATE Журнал SET Оценка = ? WHERE Id_Журнала_РК = ?"
        self.cursor.execute(query, (grade, record_id))
        self.connection.commit()

    def update_journal_status(self, record_id, status):
        """Обновление статуса посещения."""
        query = "UPDATE Журнал SET Статус_посещения = ? WHERE Id_Журнала_РК = ?"
        self.cursor.execute(query, (status, record_id))
        self.connection.commit()

    def update_journal_work_type(self, record_id, work_type):
        """Обновление типа работы."""
        query = "UPDATE Журнал SET Тип_работы = ? WHERE Id_Журнала_РК = ?"
        self.cursor.execute(query, (work_type, record_id))
        self.connection.commit()

    def get_students_by_group(self, group_id):
        """Получить студентов по группе."""
        query = """
            SELECT Id_студента_РК as Id, фамилия, имя, отчество
            FROM Студент
            WHERE Id_группы_FK = ?
            ORDER BY фамилия, имя
        """
        self.cursor.execute(query, (group_id,))
        return self.cursor.fetchall()

    # ============ ПОСЕЩАЕМОСТЬ ============

    def get_attendance(self, group_id=None, discipline_id=None, date=None):
        """
        Получить посещаемость с фильтрами.
        Если group_id не указан — возвращает все записи за дату.
        """
        if not date:
            return []

        # Если группа не выбрана — показываем все записи за дату
        if not group_id:
            query = """
                    SELECT
                        Журнал.Id_Журнала_РК as record_id,
                        Журнал.Статус_посещения as статус,
                        Журнал.Оценка as оценка,
                        Журнал.Тип_работы as тип_работы,
                        Группа.Id_группы_РК as группа_Id,
                        Группа.названия as Группа,
                        Дисциплина.Название as Дисциплина,
                        '—' as ФИО
                    FROM Журнал
                    LEFT JOIN Группа ON Журнал.Id_Группы_FK = Группа.Id_группы_РК
                    LEFT JOIN Дисциплина ON Журнал.Id_Дисциплина_FK = Дисциплина.Id_Дисциплины_РК
                    WHERE Журнал.Дата_занятия = ?
                """
            params = [date]

            if discipline_id:
                query += " AND Журнал.Id_Дисциплина_FK = ?"
                params.append(discipline_id)

            query += " ORDER BY Группа.названия"

            self.cursor.execute(query, params)
            return self.cursor.fetchall()

        # Выбрана конкретная группа — показываем студентов
        students = self.get_students_by_group(group_id)

        result = []

        for student in students:
            query_record = """
                SELECT
                    Журнал.Id_Журнала_РК as record_id,
                    Журнал.Статус_посещения as статус,
                    Журнал.Оценка as оценка,
                    Журнал.Тип_работы as тип_работы
                FROM Журнал
                WHERE Журнал.Id_Группы_FK = ?
                  AND Журнал.Id_студента_FK = ?
                  AND Журнал.Id_Дисциплина_FK = ?
                  AND Журнал.Дата_занятия = ?
                LIMIT 1
            """

            params = [group_id, student["Id"], discipline_id, date]

            self.cursor.execute(query_record, params)

            record = self.cursor.fetchone()

            result.append(
                {
                    "студент_Id": student["Id"],
                    "ФИО": f"{student['фамилия']} {student['имя']}",
                    "record_id": record["record_id"] if record else None,
                    "статус": record["статус"] if record else "",
                    "оценка": record["оценка"] if record else "",
                    "тип_работы": record["тип_работы"] if record else "",
                }
            )

        return result

    # ============ ОТЧЁТЫ ============

    def report_grades_by_group(self, group_id, date_from=None, date_to=None):
        """
        Отчёт: успеваемость по группе.
        Возвращает средний балл по каждому студенту.
        """
        query = """
            SELECT
                Студент.Id_студента_РК as студент_Id,
                Студент.фамилия,
                Студент.имя,
                AVG(Журнал.Оценка) as средний_балл,
                COUNT(Журнал.Оценка) as кол_оценок,
                MAX(Журнал.Оценка) as макс_балл,
                MIN(Журнал.Оценка) as мин_балл
            FROM Студент
            LEFT JOIN Журнал ON Студент.Id_группы_FK = Журнал.Id_Группы_FK
            WHERE Студент.Id_группы_FK = ?
              AND Журнал.Оценка IS NOT NULL
        """
        params = [group_id]

        if date_from:
            query += " AND Журнал.Дата_занятия >= ?"
            params.append(date_from)
        if date_to:
            query += " AND Журнал.Дата_занятия <= ?"
            params.append(date_to)

        query += " GROUP BY Студент.Id_студента_РК ORDER BY средний_балл DESC"

        self.cursor.execute(query, params)
        return self.cursor.fetchall()

    def report_attendance_by_group(self, group_id, date_from=None, date_to=None):
        """
        Отчёт: посещаемость по группе.
        Возвращает статистику посещений по каждому студенту.
        """
        query = """
            SELECT
                Студент.Id_студента_РК as студент_Id,
                Студент.фамилия,
                Студент.имя,
                COUNT(Журнал.Id_Журнала_РК) as всего_занятий,
                SUM(CASE WHEN Журнал.Статус_посещения = 'был' THEN 1 ELSE 0 END) as был,
                SUM(CASE WHEN Журнал.Статус_посещения = 'не был' THEN 1 ELSE 0 END) as не_был,
                SUM(CASE WHEN Журнал.Статус_посещения = 'опоздал' THEN 1 ELSE 0 END) as опоздал,
                SUM(CASE WHEN Журнал.Статус_посещения = 'уважительная причина' THEN 1 ELSE 0 END) as уваж
            FROM Студент
            LEFT JOIN Журнал ON Студент.Id_группы_FK = Журнал.Id_Группы_FK
            WHERE Студент.Id_группы_FK = ?
        """
        params = [group_id]

        if date_from:
            query += " AND Журнал.Дата_занятия >= ?"
            params.append(date_from)
        if date_to:
            query += " AND Журнал.Дата_занятия <= ?"
            params.append(date_to)

        query += " GROUP BY Студент.Id_студента_РК ORDER BY Студент.фамилия"

        self.cursor.execute(query, params)
        return self.cursor.fetchall()

    def report_student_summary(self, student_id, date_from=None, date_to=None):
        """
        Отчёт: сводка по студенту.
        Возвращает все оценки и посещения студента.
        """
        query = """
            SELECT
                Журнал.Дата_занятия as дата,
                Дисциплина.Название as дисциплина,
                Журнал.Статус_посещения as статус,
                Журнал.Оценка as оценка,
                Журнал.Тип_работы as тип_работы,
                Преподаватель.фамилия || ' ' || Преподаватель.имя as преподаватель
            FROM Журнал
            LEFT JOIN Дисциплина ON Журнал.Id_Дисциплина_FK = Дисциплина.Id_Дисциплины_РК
            LEFT JOIN Преподаватель ON Журнал.Id_Преподаватели_FK = Преподаватель.Id_Преподавателя_РК
            WHERE Журнал.Id_студента_FK = ?
        """
        params = [student_id]

        if date_from:
            query += " AND Журнал.Дата_занятия >= ?"
            params.append(date_from)
        if date_to:
            query += " AND Журнал.Дата_занятия <= ?"
            params.append(date_to)

        query += " ORDER BY Журнал.Дата_занятия DESC"

        self.cursor.execute(query, params)
        return self.cursor.fetchall()

    def save_attendance_record(
        self,
        record_id,
        group_id,
        student_id,
        teacher_id,
        discipline_id,
        date,
        status,
        grade=None,
    ):
        """Сохранить или обновить запись о посещаемости."""

        if record_id:
            query = """
                UPDATE Журнал
                SET Статус_посещения = ?,
                    Оценка = ?
                WHERE Id_Журнала_РК = ?
            """

            self.cursor.execute(query, (status, grade, record_id))
            self.connection.commit()

            return record_id

        else:
            query = """
                INSERT INTO Журнал
                (
                    Id_Группы_FK,
                    Id_студента_FK,
                    Id_Преподаватели_FK,
                    Id_Дисциплина_FK,
                    Дата_занятия,
                    Статус_посещения,
                    Оценка,
                    Тип_работы
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, NULL)
            """

            self.cursor.execute(
                query,
                (
                    group_id,
                    student_id,
                    teacher_id,
                    discipline_id,
                    date,
                    status,
                    grade,
                ),
            )

            self.connection.commit()

            return self.cursor.lastrowid


# INSERT INTO Пользователь (логин, пароль, роль) VALUES ('admin', 'admin', 'Администратор');
# INSERT INTO Пользователь (логин, пароль, роль) VALUES ('petrova', '123', 'Преподаватель');
# INSERT INTO Пользователь (логин, пароль, роль) VALUES ('ivanov', '123', 'Студент');
