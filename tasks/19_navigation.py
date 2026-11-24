# Практика 19 — NavigationBar: переключение экранов
# ЗАДАЧА: Мини-приложение городской среды
# Откройте соответствующий lessons/19_navigation.md перед работой.
# TODO помечает места, которые нужно дополнить самостоятельно.

import flet as ft


def main(page: ft.Page):
    page.title = "Мой город"
    content = ft.Column(controls=[ft.Text("События", size=24)])

    screen_events = ft.Column([
        ft.Text("События", size=24, weight=ft.FontWeight.BOLD),
        ft.Text("Концерт в парке"),
        ft.Text("Выставка в музее"),
    ])

    screen_places = ft.Column([
        ft.Text("Места", size=24, weight=ft.FontWeight.BOLD),
        ft.Text("Центральный парк"),
        ft.Text("Городская библиотека"),
    ])

    name_input = ft.TextField(label="Ваше имя")
    save_button = ft.Button("Сохранить")
    screen_profile = ft.Column([
        ft.Text("Профиль", size=24, weight=ft.FontWeight.BOLD), name_input, save_button
    ])

    def show_screen(e):
        # TODO: отображайте разные элементы в зависимости от selected_index.
        index = e.control.selected_index
        if index == 0:
            content.controls = [screen_events]
        elif index ==1:
            content.controls =[screen_places]
        elif index ==2:
            content.controls = [screen_profile]

        page.update()

    page.navigation_bar = ft.NavigationBar(destinations=[
        ft.NavigationBarDestination(icon=ft.Icons.EVENT, label="События"),
        ft.NavigationBarDestination(icon=ft.Icons.PLACE, label="Места"),
        ft.NavigationBarDestination(icon=ft.Icons.PERSON, label="Профиль"),
    ], on_change=show_screen)
    page.add(content)


if __name__ == "__main__":
    ft.run(main)
