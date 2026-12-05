import flet as ft
import httpx

API_URL = "https://ygtnw.website/api/v1"

def main(page: ft.Page):
    page.title = "SecureSys Mobile"
    page.window.icon = "logo.png"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0F172A"
    page.padding = 16
    page.window.width = 410
    page.window.height = 760

    state = {"token": None, "user": None}

    def headers():
        return {"Accept": "application/json", "Authorization": f"Bearer {state['token']}"}
    
    def confirmar_accion(mensaje: str, al_confirmar):
        def cerrar_dialogo(e):
            page.pop_dialog()

        def aceptar(e):
            page.pop_dialog()
            al_confirmar()

        dialogo = ft.AlertDialog(
            modal=True,
            title=ft.Text("Confirmar acción", weight=ft.FontWeight.BOLD),
            content=ft.Text(mensaje),
            actions=[
                ft.Button("Cancelar", bgcolor="#475569", color=ft.Colors.WHITE, on_click=cerrar_dialogo),
                ft.Button("Sí, continuar", bgcolor="#2563EB", color=ft.Colors.WHITE, on_click=aceptar),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        page.show_dialog(dialogo)    

    def mostrar_panel():
        page.controls.clear()
        page.vertical_alignment = ft.MainAxisAlignment.START
        user = state["user"]
        es_admin = user.get("role") == "admin"

        contenedor_vista = ft.Column(expand=True)

        # --- VISTA 1: REPORTES ---
        def vista_reportes():
            lista_rep = ft.Column(spacing=8, scroll=ft.ScrollMode.AUTO, expand=True)
            nom_rep = ft.TextField(label="Nombre", value=user["name"], disabled=True, dense=True, border_radius=10)
            email_rep = ft.TextField(label="Email", value=user["email"], disabled=True, dense=True, border_radius=10)
            d_rep = ft.TextField(label="Descripción", multiline=True, min_lines=3, dense=True, border_radius=10)
            m_rep = ft.Text("", size=12)
            edit_rep = {"id": None}

            def limpiar_rep(e=None):
                edit_rep["id"] = None
                nom_rep.value = user["name"]
                email_rep.value = user["email"]
                d_rep.value = ""
                btn_rep.content = "Guardar"
                btn_rep.bgcolor = "#16A34A"
                btn_cancel_rep.visible = False
                page.update()

            def preparar_edicion_rep(item):
                edit_rep["id"] = item["id"]
                nom_rep.value = item["name"]
                email_rep.value = item["email"]
                d_rep.value = item["description"]
                btn_rep.content = "Actualizar"
                btn_rep.bgcolor = "#D97706"
                btn_cancel_rep.visible = True
                m_rep.value = f"Editando reporte #{item['id']}"
                m_rep.color = "#FBBF24"
                page.update()

            def eliminar_rep(rid):
                r = httpx.delete(f"{API_URL}/reports/{rid}", headers=headers(), timeout=10)
                if r.status_code == 200:
                    m_rep.value, m_rep.color = "Reporte eliminado", ft.Colors.GREEN_400
                    cargar_rep()
                else:
                    m_rep.value, m_rep.color = f"Error al eliminar ({r.status_code})", ft.Colors.RED_400
                page.update()

            def cargar_rep(e=None):
                lista_rep.controls.clear()
                try:
                    r = httpx.get(f"{API_URL}/reports", headers=headers(), timeout=10)
                    if r.status_code == 200:
                        items = r.json().get("data", [])
                        if not items:
                            lista_rep.controls.append(ft.Text("No hay reportes.", color="#94A3B8"))
                        for item in items:
                            acciones = []
                            if es_admin:
                                acciones = [
                                    ft.IconButton(
                                        ft.Icons.EDIT,
                                        icon_color="#60A5FA",
                                        tooltip="Editar",
                                        on_click=lambda e, rep=item: preparar_edicion_rep(rep),
                                    ),
                                    ft.IconButton(
                                        ft.Icons.DELETE,
                                        icon_color=ft.Colors.RED_400,
                                        tooltip="Eliminar",
                                        on_click=lambda e, rid=item["id"]: confirmar_accion(
                                            "¿Seguro que quieres eliminar datos?",
                                            lambda: eliminar_rep(rid),
                                        ),    
                                    ),
                                ]
                            lista_rep.controls.append(
                                ft.Card(
                                    bgcolor="#1E293B",
                                    content=ft.Container(
                                        padding=10,
                                        content=ft.Row([
                                            ft.Column([
                                                ft.Text(item["name"], weight=ft.FontWeight.BOLD),
                                                ft.Text(item["description"], size=13, color="#CBD5E1"),
                                                ft.Text(f"Email: {item['email']}", size=11, color="#60A5FA"),
                                            ], spacing=2, expand=True),
                                            *acciones,
                                        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                                    ),
                                )
                            )
                except Exception as ex:
                    lista_rep.controls.append(ft.Text(f"Error: {ex}", color=ft.Colors.RED_400))
                page.update()

            def guardar_o_actualizar_rep(e):
                if not d_rep.value or not d_rep.value.strip():
                    m_rep.value, m_rep.color = "Escribe la descripción del reporte", ft.Colors.AMBER_400
                    page.update()
                    return

                def ejecutar_rep():
                    if edit_rep["id"] is None:
                        payload = {"name": user["name"], "email": user["email"], "description": d_rep.value.strip()}
                        r = httpx.post(f"{API_URL}/reports", json=payload, headers=headers(), timeout=10)
                        ok_msg = "Reporte guardado correctamente"
                    else:
                        payload = {"description": d_rep.value.strip()}
                        r = httpx.put(f"{API_URL}/reports/{edit_rep['id']}", json=payload, headers=headers(), timeout=10)
                        ok_msg = "Reporte actualizado"

                    if r.status_code in (200, 201):
                        limpiar_rep()
                        m_rep.value, m_rep.color = ok_msg, ft.Colors.GREEN_400
                        cargar_rep()
                    else:
                        m_rep.value, m_rep.color = f"Error ({r.status_code})", ft.Colors.RED_400
                    page.update()

                if edit_rep["id"] is None:
                    ejecutar_rep()
                else:
                    confirmar_accion("¿Seguro que quieres actualizar datos?", ejecutar_rep)


            btn_rep = ft.Button("Guardar", icon=ft.Icons.SAVE, bgcolor="#16A34A", color=ft.Colors.WHITE, on_click=guardar_o_actualizar_rep)
            btn_cancel_rep = ft.Button("Cancelar", bgcolor="#475569", color=ft.Colors.WHITE, visible=False, on_click=limpiar_rep)

            contenedor_vista.controls = [
                ft.Text("Nuevo Registro", size=16, weight=ft.FontWeight.BOLD),
                nom_rep,
                email_rep,
                d_rep,
                ft.Row([btn_rep, btn_cancel_rep], spacing=8),
                m_rep,
                ft.Divider(color="#334155"),
                ft.Row([
                    ft.Text("Reportes", weight=ft.FontWeight.BOLD),
                    ft.IconButton(ft.Icons.REFRESH, on_click=cargar_rep),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                lista_rep,
            ]
            page.update()
            cargar_rep()

        # --- VISTA 2: CLIENTES ---
        def vista_clientes():
            lista_cli = ft.Column(spacing=8, scroll=ft.ScrollMode.AUTO, expand=True)
            c_nom = ft.TextField(label="Nombre cliente", dense=True, border_radius=10)
            c_doc = ft.TextField(label="Documento", dense=True, border_radius=10)
            c_eda = ft.TextField(label="Edad", keyboard_type=ft.KeyboardType.NUMBER, dense=True, border_radius=10)
            m_cli = ft.Text("", size=12)
            edit_cli = {"id": None}

            def limpiar_cli(e=None):
                edit_cli["id"] = None
                c_nom.value = c_doc.value = c_eda.value = ""
                btn_cli.content = "Guardar Cliente"
                btn_cli.bgcolor = "#2563EB"
                btn_cancel_cli.visible = False
                page.update()

            def preparar_edicion_cli(c):
                edit_cli["id"] = c["id"]
                c_nom.value = c["name"]
                c_doc.value = str(c["document"])
                c_eda.value = str(c["age"])
                btn_cli.content = "Actualizar Cliente"
                btn_cli.bgcolor = "#D97706"
                btn_cancel_cli.visible = True
                m_cli.value = f"Editando cliente #{c['id']}"
                m_cli.color = "#FBBF24"
                page.update()

            def eliminar_cli(cid):
                r = httpx.delete(f"{API_URL}/clients/{cid}", headers=headers(), timeout=10)
                if r.status_code == 200:
                    m_cli.value, m_cli.color = "Cliente eliminado", ft.Colors.GREEN_400
                    cargar_cli()
                else:
                    m_cli.value, m_cli.color = f"Error al eliminar ({r.status_code})", ft.Colors.RED_400
                page.update()

            def cargar_cli(e=None):
                lista_cli.controls.clear()
                try:
                    r = httpx.get(f"{API_URL}/clients", headers=headers(), timeout=10)
                    if r.status_code == 200:
                        for c in r.json().get("data", []):
                            lista_cli.controls.append(
                                ft.Card(
                                    bgcolor="#1E293B",
                                    content=ft.Container(
                                        padding=10,
                                        content=ft.Row([
                                            ft.Column([
                                                ft.Text(c["name"], weight=ft.FontWeight.BOLD),
                                                ft.Text(f"Doc: {c['document']} | {c['age']} años", size=12, color="#94A3B8"),
                                            ], spacing=2, expand=True),
                                            ft.IconButton(
                                                ft.Icons.EDIT,
                                                icon_color="#60A5FA",
                                                tooltip="Editar",
                                                on_click=lambda e, item=c: preparar_edicion_cli(item),
                                            ),
                                            ft.IconButton(
                                                ft.Icons.DELETE,
                                                icon_color=ft.Colors.RED_400,
                                                tooltip="Eliminar",
                                                on_click=lambda e, cid=c["id"]: confirmar_accion(
                                                    "¿Seguro que quieres eliminar datos?",
                                                    lambda: eliminar_cli(cid),
                                                ),
                                            ),                                                                
                                        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                                    ),
                                )
                            )
                except Exception:
                    pass
                page.update()

            def guardar_o_actualizar_cli(e):
                if not c_nom.value or not c_doc.value or not c_eda.value:
                    m_cli.value, m_cli.color = "Completa los campos", ft.Colors.AMBER_400
                    page.update()
                    return

                def ejecutar_cli():
                    payload = {
                        "name": c_nom.value.strip(),
                        "document": c_doc.value.strip(),
                        "age": int(c_eda.value),
                    }
                    if edit_cli["id"] is None:
                        r = httpx.post(f"{API_URL}/clients", json=payload, headers=headers(), timeout=10)
                        ok_msg = "Cliente guardado"
                    else:
                        r = httpx.put(f"{API_URL}/clients/{edit_cli['id']}", json=payload, headers=headers(), timeout=10)
                        ok_msg = "Cliente actualizado"

                    if r.status_code in (200, 201):
                        limpiar_cli()
                        m_cli.value, m_cli.color = ok_msg, ft.Colors.GREEN_400
                        cargar_cli()
                    else:
                        m_cli.value, m_cli.color = f"Error ({r.status_code})", ft.Colors.RED_400
                    page.update()

                if edit_cli["id"] is None:
                    ejecutar_cli()
                else:
                    confirmar_accion("¿Seguro que quieres actualizar datos?", ejecutar_cli)

            btn_cli = ft.Button("Guardar Cliente", icon=ft.Icons.PERSON_ADD, bgcolor="#2563EB", color=ft.Colors.WHITE, on_click=guardar_o_actualizar_cli)
            btn_cancel_cli = ft.Button("Cancelar", bgcolor="#475569", color=ft.Colors.WHITE, visible=False, on_click=limpiar_cli)

            contenedor_vista.controls = [
                c_nom,
                ft.Row([ft.Container(c_doc, expand=True), ft.Container(c_eda, width=85)]),
                ft.Row([btn_cli, btn_cancel_cli], spacing=8),
                m_cli,
                ft.Divider(color="#334155"),
                ft.Row([
                    ft.Text("Clientes", weight=ft.FontWeight.BOLD),
                    ft.IconButton(ft.Icons.REFRESH, on_click=cargar_cli),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                lista_cli,
            ]
            page.update()
            cargar_cli()


        # --- VISTA 3: EMPLEADOS ---
        def vista_empleados():
            lista_emp = ft.Column(spacing=8, scroll=ft.ScrollMode.AUTO, expand=True)
            e_nom = ft.TextField(label="Nombre empleado", dense=True, border_radius=10)
            e_doc = ft.TextField(label="Documento", dense=True, border_radius=10)
            e_rol = ft.TextField(label="Cargo", dense=True, border_radius=10)
            e_eda = ft.TextField(label="Edad", keyboard_type=ft.KeyboardType.NUMBER, dense=True, border_radius=10)
            m_emp = ft.Text("", size=12)
            edit_emp = {"id": None}

            def limpiar_emp(e=None):
                edit_emp["id"] = None
                e_nom.value = e_doc.value = e_rol.value = e_eda.value = ""
                btn_emp.content = "Guardar Empleado"
                btn_emp.bgcolor = "#2563EB"
                btn_cancel_emp.visible = False
                page.update()

            def preparar_edicion_emp(emp):
                edit_emp["id"] = emp["id"]
                e_nom.value = emp["name"]
                e_doc.value = str(emp["document"])
                e_rol.value = emp["role"]
                e_eda.value = str(emp["age"])
                btn_emp.content = "Actualizar Empleado"
                btn_emp.bgcolor = "#D97706"
                btn_cancel_emp.visible = True
                m_emp.value = f"Editando empleado #{emp['id']}"
                m_emp.color = "#FBBF24"
                page.update()

            def eliminar_emp(eid):
                r = httpx.delete(f"{API_URL}/employes/{eid}", headers=headers(), timeout=10)
                if r.status_code == 200:
                    m_emp.value, m_emp.color = "Empleado eliminado", ft.Colors.GREEN_400
                    cargar_emp()
                else:
                    m_emp.value, m_emp.color = f"Error al eliminar ({r.status_code})", ft.Colors.RED_400
                page.update()

            def cargar_emp(e=None):
                lista_emp.controls.clear()
                try:
                    r = httpx.get(f"{API_URL}/employes", headers=headers(), timeout=10)
                    if r.status_code == 200:
                        for emp in r.json().get("data", []):
                            lista_emp.controls.append(
                                ft.Card(
                                    bgcolor="#1E293B",
                                    content=ft.Container(
                                        padding=10,
                                        content=ft.Row([
                                            ft.Column([
                                                ft.Text(emp["name"], weight=ft.FontWeight.BOLD),
                                                ft.Text(f"{emp['role']} | Doc: {emp['document']} | {emp['age']} años", size=12, color="#94A3B8"),
                                            ], spacing=2, expand=True),
                                            ft.IconButton(
                                                ft.Icons.EDIT,
                                                icon_color="#60A5FA",
                                                tooltip="Editar",
                                                on_click=lambda e, item=emp: preparar_edicion_emp(item),
                                            ),
                                            ft.IconButton(
                                                ft.Icons.DELETE,
                                                icon_color=ft.Colors.RED_400,
                                                tooltip="Eliminar",
                                                on_click=lambda e, eid=emp["id"]: confirmar_accion(
                                                    "¿Seguro que quieres eliminar datos?",
                                                    lambda: eliminar_emp(eid),
                                                ),
                                            ),
                                        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                                    ),
                                )
                            )
                except Exception:
                    pass
                page.update()

            def guardar_o_actualizar_emp(e):
                if not e_nom.value or not e_doc.value or not e_rol.value or not e_eda.value:
                    m_emp.value, m_emp.color = "Completa los campos", ft.Colors.AMBER_400
                    page.update()
                    return

                def ejecutar_emp():
                    payload = {
                        "name": e_nom.value.strip(),
                        "document": e_doc.value.strip(),
                        "role": e_rol.value.strip(),
                        "age": int(e_eda.value),
                    }
                    if edit_emp["id"] is None:
                        r = httpx.post(f"{API_URL}/employes", json=payload, headers=headers(), timeout=10)
                        ok_msg = "Empleado guardado"
                    else:
                        r = httpx.put(f"{API_URL}/employes/{edit_emp['id']}", json=payload, headers=headers(), timeout=10)
                        ok_msg = "Empleado actualizado"

                    if r.status_code in (200, 201):
                        limpiar_emp()
                        m_emp.value, m_emp.color = ok_msg, ft.Colors.GREEN_400
                        cargar_emp()
                    else:
                        m_emp.value, m_emp.color = f"Error ({r.status_code})", ft.Colors.RED_400
                    page.update()

                if edit_emp["id"] is None:
                    ejecutar_emp()
                else:
                    confirmar_accion("¿Seguro que quieres actualizar datos?", ejecutar_emp)

            btn_emp = ft.Button("Guardar Empleado", icon=ft.Icons.BADGE, bgcolor="#2563EB", color=ft.Colors.WHITE, on_click=guardar_o_actualizar_emp)
            btn_cancel_emp = ft.Button("Cancelar", bgcolor="#475569", color=ft.Colors.WHITE, visible=False, on_click=limpiar_emp)

            contenedor_vista.controls = [
                e_nom, e_rol,
                ft.Row([ft.Container(e_doc, expand=True), ft.Container(e_eda, width=85)]),
                ft.Row([btn_emp, btn_cancel_emp], spacing=8),
                m_emp,
                ft.Divider(color="#334155"),
                ft.Row([
                    ft.Text("Empleados", weight=ft.FontWeight.BOLD),
                    ft.IconButton(ft.Icons.REFRESH, on_click=cargar_emp),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                lista_emp,
            ]
            page.update()
            cargar_emp()
      

        def logout(e):
            try:
                httpx.post(f"{API_URL}/logout", headers=headers(), timeout=5)
            except Exception:
                pass
            state["token"] = state["user"] = None
            mostrar_login()

        # Barra de navegación superior según rol
        nav_buttons = [
            ft.Button("Reportes", bgcolor="#2563EB", color=ft.Colors.WHITE, on_click=lambda e: vista_reportes()),
        ]
        if es_admin:
            nav_buttons.extend([
                ft.Button("Clientes", bgcolor="#1E293B", color=ft.Colors.WHITE, on_click=lambda e: vista_clientes()),
                ft.Button("Empleados", bgcolor="#1E293B", color=ft.Colors.WHITE, on_click=lambda e: vista_empleados()),
            ])

        page.add(
            ft.Row([
                ft.Column([
                    ft.Text(f"Hola, {user['name']}", size=18, weight=ft.FontWeight.BOLD),
                    ft.Text(f"ROL: {user.get('role', 'user').upper()}", size=11, color="#60A5FA", weight=ft.FontWeight.BOLD),
                ], spacing=0),
                ft.IconButton(ft.Icons.LOGOUT, icon_color=ft.Colors.RED_400, on_click=logout),
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ft.Row(nav_buttons, spacing=8),
            ft.Divider(color="#334155"),
            contenedor_vista,
        )
        vista_reportes()

    def mostrar_login():
        page.controls.clear()
        page.vertical_alignment = ft.MainAxisAlignment.CENTER
        email = ft.TextField(label="Correo electrónico", prefix_icon=ft.Icons.EMAIL_OUTLINED, border_radius=12, filled=True, fill_color="#0F172A")
        pwd = ft.TextField(label="Contraseña", prefix_icon=ft.Icons.LOCK_OUTLINE, password=True, can_reveal_password=True, border_radius=12, filled=True, fill_color="#0F172A")
        msg = ft.Text("", size=13, text_align=ft.TextAlign.CENTER)

        def login(e):
            if not email.value or not pwd.value:
                msg.value, msg.color = "Ingresa correo y contraseña", ft.Colors.AMBER_400
                page.update()
                return
            msg.value, msg.color = "Conectando...", ft.Colors.BLUE_300
            page.update()
            try:
                r = httpx.post(f"{API_URL}/login", json={"email": email.value.strip(), "password": pwd.value}, headers={"Accept": "application/json"}, timeout=12)
                if r.status_code == 200:
                    body = r.json()
                    state["token"], state["user"] = body["token"], body["user"]
                    mostrar_panel()
                    return
                msg.value, msg.color = "Credenciales incorrectas", ft.Colors.RED_400
            except Exception:
                msg.value, msg.color = "Sin conexión al servidor", ft.Colors.RED_400
            page.update()

        pwd.on_submit = login
        page.add(
            ft.Container(
                width=360, padding=28, bgcolor="#1E293B", border_radius=20, border=ft.Border.all(1, "#334155"),
                content=ft.Column([
                    ft.Image(src="logo.png", width=85, height=85, fit=ft.BoxFit.CONTAIN),
                    ft.Text("SecureSys", size=28, weight=ft.FontWeight.BOLD),
                    email, pwd,
                    ft.Button("Iniciar Sesión", bgcolor="#2563EB", color=ft.Colors.WHITE, height=46, width=float("inf"), on_click=login),
                    msg,
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=14),
            )
        )
        page.update()

    mostrar_login()

ft.run(main)
