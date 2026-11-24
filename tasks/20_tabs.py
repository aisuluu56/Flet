# Практика 20 — Tabs, TabBar и TabBarView
# ЗАДАЧА: Вкладки карточки учебного курса
# Откройте соответствующий lessons/20_tabs.md перед работой.
# TODO помечает места, которые нужно дополнить самостоятельно.

import flet as ft

def main(page: ft.Page):
    page.title = "Курс"
    tabs = ft.Tabs(
        length=3,
        expand=True,
        content=ft.Column(
            expand=True,
            controls=[
                ft.TabBar(tabs=[
                    ft.Tab(label="Программа"),
                    ft.Tab(label="Преподаватель"),
                    ft.Tab(label="Отзывы (2)"),
                ]),
                ft.TabBarView(
                    expand=True,
                    controls=[
                        ft.Column(controls=[
                            ft.Text("Введение в Питон"),
                            ft.Text("Типы данных"),
                            ft.Text("Циклы"),
                            ft.Text("Функции"),
                        ]),
                        ft.Column(controls=[
                            ft.Text("Анна Петрова", weight=ft.FontWeight.BOLD),
                            ft.Text("Разработчик, 8 лет опыта"),
                        ]),
                        ft.Column(controls=[
                            ft.Card(content=ft.Text("Иван: Много практики, мне нравится")),
                            ft.Card(content=ft.Text("Мария: Отличные курсы, мне нравится")),
                        ]),
                    ],
                ),
            ],
        ),
    )
    page.add(tabs)
    # TODO: третья вкладка и полноценное содержимое всех вкладок.
if __name__ == "__main__":
    ft.run(main)