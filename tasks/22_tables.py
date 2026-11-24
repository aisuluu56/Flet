# Практика 22 — DataTable: табличные данные и сортировка
# ЗАДАЧА: Табель посещаемости
# Откройте соответствующий lessons/22_tables.md перед работой.
# TODO помечает места, которые нужно дополнить самостоятельно.

import flet as ft

STUDENTS = [
    {"name": "Анна", "absences": 1, "grade": 4.8},
    {"name": "Борис", "absences": 5, "grade": 3.9},
    {"name": "Вера", "absences": 0, "grade": 4.6},
    {"name": "Лера", "absences": 0, "grade": 4.4},
    {"name": "Кира", "absences": 0, "grade": 2.6},
]


def main(page: ft.Page):
    is_ascending = True

    def make_rows():
        return [ft.DataRow(cells=[
            ft.DataCell(ft.Text(s["name"])),
            ft.DataCell(ft.Text(str(s["absences"]))),
            ft.DataCell(ft.Text(f"{s['grade']:.1f}")),
            ft.DataCell(ft.TextButton("Подробнее",
                on_click=lambda e, n=s["name"]: print(f"Выбран: {n}")))
        ]) for s in STUDENTS]

    def sort_absences(e):
        nonlocal is_ascending
        is_ascending = not is_ascending
        STUDENTS.sort(key=lambda x: x["absences"], reverse=not is_ascending)
        table.rows = make_rows()
        table.sort_column_index = 1
        table.sort_ascending = is_ascending
        page.update()

    table = ft.DataTable(columns=[
        ft.DataColumn(label=ft.Text("Студент")),
        ft.DataColumn(label=ft.Text("Пропуски"), numeric=True, on_sort=sort_absences),
        ft.DataColumn(label=ft.Text("Средний балл"), numeric=True),
        ft.DataColumn(label=ft.Text("Действие")),
    ], rows=make_rows())
    page.add(ft.Row(scroll=ft.ScrollMode.AUTO, controls=[table]))
    # TODO: третий столбец, больше студентов и обработчик on_sort.


if __name__ == "__main__":
    ft.run(main)

