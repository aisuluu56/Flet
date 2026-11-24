# Практика 21 — View и маршруты: многоэкранное приложение
# ЗАДАЧА: Маршруты для списка музеев
# Откройте соответствующий lessons/21_routes.md перед работой.
# TODO помечает места, которые нужно дополнить самостоятельно.

import flet as ft

MUSEUMS = {"1": "Музей космоса", "2": "Музей истории"}


def main(page: ft.Page):
    async def go_to_museum(museum_id: str):
        # TODO: await page.push_route(f"/museum/{museum_id}")
        await page.push_route(f"/museum/{museum_id}")

    def route_changed(e=None):
        page.views.clear()

        page.views.append(ft.View(route="/", controls=[
            ft.AppBar(title=ft.Text("Музеи")),
            # TODO: создайте по кнопке для каждого музея.
            *[ft.Button(name, on_click=lambda e, mid=mid: page.run_task(go_to_museum, mid))
              for mid, name in MUSEUMS.items()],
        ]))

        # TODO: дополняйте стек View при маршрутах /museum/1 и /museum/2.
        if page.route.startswith("/museum"):
            museum_id = page.route.split("/")[-1]
            if museum_id in MUSEUMS:
                page.views.append(ft.View(route=page.route, controls=[
                    ft.AppBar(title=ft.Text(MUSEUMS[museum_id])),
                    ft.Text(f"Описание для {MUSEUMS[museum_id]}", size=18),
                ]))
            else:
                page.views.append(ft.View(route=page.route, controls=[
                    ft.AppBar(title=ft.Text("Ошибка")),
                    ft.Text("Музей не найден"),
                ]))
        
        page.update()

    def view_pop(e):
        page.views.pop()
        top_view = page.views[-1]
        page.go(top_view.route)

    page.on_route_change = route_changed
    page.on_views_pop = view_pop
    route_changed()


if __name__ == "__main__":
    ft.run(main)
