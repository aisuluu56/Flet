# Практика 18 — SnackBar и AlertDialog: обратная связь
# ЗАДАЧА: Подтверждение удаления профиля
# Откройте соответствующий lessons/18_dialogs.md перед работой.
# TODO помечает места, которые нужно дополнить самостоятельно.

import flet as ft


def main(page: ft.Page):
    page.title = "Профиль"
    status = ft.Text("Профиль существует")
    dialog = None

    def confirm_delete(e):
        status.value = "Профиль удалён"
        page.pop_dialog()
        page.show_dialog(ft.SnackBar(ft.Text("Профиль удалён")))
        page.update()

    def request_delete(e):
        nonlocal dialog
        dialog = ft.AlertDialog(
            title=ft.Text("Подтверждение"),
            content=ft.Text("Вы уверены, что хотите удалить профиль?"),
            actions=[
                ft.TextButton("Удалить", on_click=confirm_delete),
                ft.TextButton("Отмена", on_click=lambda e: page.pop_dialog()),
            ],
        )
        page.show_dialog(dialog)

    card = ft.Card(
        content=ft.Container(
            padding=20,
            content=ft.Column([
                status,
                ft.Button("Удалить профиль", on_click=request_delete),
            ]),
        )
    )

    page.add(card)


if __name__ == "__main__":
    ft.run(main)

# TODO: открыть AlertDialog с кнопками «Удалить» и «Отмена».