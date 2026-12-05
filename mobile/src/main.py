import flet as ft
import httpx

API_URL = "https://ygtnw.website/api/v1"


def main(page: ft.Page):
    page.title = "SecureSys - Iniciar Sesión"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0F172A"
    page.padding = 24
    page.window.width = 400
    page.window.height = 750
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    state = {"token": None, "user": None}

    def mostrar_bienvenida():
        page.controls.clear()
        page.vertical_alignment = ft.MainAxisAlignment.START
        user = state["user"]

        def cerrar_sesion(e):
            try:
                httpx.post(
                    f"{API_URL}/logout",
                    headers={
                        "Accept": "application/json",
                        "Authorization": f"Bearer {state['token']}",
                    },
                    timeout=5,
                )
            except Exception:
                pass
            state["token"] = None
            state["user"] = None
            mostrar_login()

        page.add(
            ft.Container(
                padding=ft.Padding.only(top=20),
                content=ft.Column(
                    [
                        ft.Row(
                            [
                                ft.Text("SecureSys", size=22, weight=ft.FontWeight.BOLD),
                                ft.IconButton(
                                    icon=ft.Icons.LOGOUT,
                                    icon_color=ft.Colors.RED_400,
                                    tooltip="Cerrar sesión",
                                    on_click=cerrar_sesion,
                                ),
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        ),
                        ft.Divider(color="#334155"),
                        ft.Card(
                            bgcolor="#1E293B",
                            content=ft.Container(
                                padding=20,
                                content=ft.Column(
                                    [
                                        ft.Icon(
                                            ft.Icons.VERIFIED_USER,
                                            size=48,
                                            color=ft.Colors.GREEN_400,
                                        ),
                                        ft.Text(
                                            f"Bienvenido, {user['name']}",
                                            size=20,
                                            weight=ft.FontWeight.BOLD,
                                        ),
                                        ft.Text(
                                            f"Correo: {user['email']}",
                                            color=ft.Colors.GREY_400,
                                        ),
                                        ft.Container(
                                            padding=ft.Padding.symmetric(horizontal=12, vertical=4),
                                            bgcolor="#2563EB",
                                            border_radius=12,
                                            content=ft.Text(
                                                f"ROL: {user.get('role', 'user').upper()}",
                                                size=12,
                                                weight=ft.FontWeight.BOLD,
                                            ),
                                        ),
                                    ],
                                    spacing=10,
                                ),
                            ),
                        ),
                    ],
                    spacing=15,
                ),
            )
        )
        page.update()

    def mostrar_login():
        page.controls.clear()
        page.vertical_alignment = ft.MainAxisAlignment.CENTER

        email_input = ft.TextField(
            label="Correo electrónico",
            hint_text="ejemplo@securesys.com",
            prefix_icon=ft.Icons.EMAIL_OUTLINED,
            keyboard_type=ft.KeyboardType.EMAIL,
            border_radius=12,
            filled=True,
            fill_color="#0F172A",
        )

        pass_input = ft.TextField(
            label="Contraseña",
            prefix_icon=ft.Icons.LOCK_OUTLINE,
            password=True,
            can_reveal_password=True,
            border_radius=12,
            filled=True,
            fill_color="#0F172A",
        )

        loader = ft.ProgressRing(width=20, height=20, stroke_width=2, visible=False)
        status_text = ft.Text("", size=13, text_align=ft.TextAlign.CENTER)

        def iniciar_sesion(e):
            if not email_input.value or not pass_input.value:
                status_text.value = "Por favor ingresa tu correo y contraseña."
                status_text.color = ft.Colors.AMBER_400
                page.update()
                return

            btn_login.disabled = True
            loader.visible = True
            status_text.value = "Verificando credenciales..."
            status_text.color = ft.Colors.BLUE_300
            page.update()

            try:
                res = httpx.post(
                    f"{API_URL}/login",
                    json={
                        "email": email_input.value.strip(),
                        "password": pass_input.value,
                    },
                    headers={"Accept": "application/json"},
                    timeout=12,
                )

                if res.status_code == 200:
                    body = res.json()
                    state["token"] = body["token"]
                    state["user"] = body["user"]
                    mostrar_bienvenida()
                    return
                elif res.status_code in (401, 422):
                    status_text.value = "Correo o contraseña incorrectos."
                    status_text.color = ft.Colors.RED_400
                else:
                    status_text.value = f"Error del servidor ({res.status_code})."
                    status_text.color = ft.Colors.RED_400
            except Exception:
                status_text.value = "No se pudo conectar con el servidor."
                status_text.color = ft.Colors.RED_400

            btn_login.disabled = False
            loader.visible = False
            page.update()

        pass_input.on_submit = iniciar_sesion

        btn_login = ft.Button(
            content=ft.Row(
                [
                    loader,
                    ft.Text("Iniciar Sesión", size=16, weight=ft.FontWeight.BOLD),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
            ),
            bgcolor="#2563EB",
            color=ft.Colors.WHITE,
            height=48,
            width=float("inf"),
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)),
            on_click=iniciar_sesion,
        )

        login_card = ft.Container(
            width=360,
            padding=28,
            bgcolor="#1E293B",
            border_radius=20,
            border=ft.Border.all(1, "#334155"),
            content=ft.Column(
                [
                    ft.Container(
                        padding=14,
                        bgcolor="#172554",
                        border_radius=50,
                        content=ft.Icon(
                            ft.Icons.SHIELD_OUTLINED,
                            size=42,
                            color="#60A5FA",
                        ),
                    ),
                    ft.Text(
                        "SecureSys",
                        size=28,
                        weight=ft.FontWeight.BOLD,
                        color=ft.Colors.WHITE,
                    ),
                    ft.Text(
                        "Ingresa tus credenciales para continuar",
                        size=13,
                        color="#94A3B8",
                        text_align=ft.TextAlign.CENTER,
                    ),
                    ft.Container(height=8),
                    email_input,
                    pass_input,
                    ft.Container(height=4),
                    btn_login,
                    status_text,
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=14,
            ),
        )

        page.add(login_card)
        page.update()

    mostrar_login()


ft.run(main)
