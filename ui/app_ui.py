from nicegui import ui
from services.vault_service import VaultService

def build_ui() -> None:
    vault = VaultService()

    ui.label("Gestor de Contraseñas Modular").classes("text-2xl font-bold q-mb-md")

    with ui.card().classes("w-full max-w-2xl q-pa-md q-mb-md"):
        ui.label("Nueva credencial").classes("text-lg font-semibold")
        service_input = ui.input("Servicio (ej. GitHub, Gmail)").classes("w-full")
        user_input = ui.input("Usuario / Correo").classes("w-full")
        pass_input = ui.input("Contraseña", password=True, password_toggle_button=True).classes("w-full")

        rows_container = ui.column().classes("w-full max-w-2xl q-gutter-sm")

        def refresh_list() -> None:
            rows_container.clear()
            items = vault.list_entries()
            with rows_container:
                if not items:
                    ui.label("No hay credenciales guardadas todavía.").classes("text-grey")
                    return
                for item in items:
                    with ui.card().classes("w-full flex items-center justify-between q-pa-sm"):
                        with ui.column().classes("q-gutter-none"):
                            ui.label(f"{item['service_name']} — {item['username']}").classes("font-bold")
                            ui.label(f"Contraseña: {item['password']}").classes("text-sm")

                        def make_delete(eid: int):
                            def _del() -> None:
                                vault.delete_entry(eid)
                                ui.notify("Registro eliminado", type="positive")
                                refresh_list()
                            return _del

                        ui.button("Eliminar", color="negative", on_click=make_delete(item["id"])).props("flat dense")

        def on_save() -> None:
            if not service_input.value or not user_input.value or not pass_input.value:
                ui.notify("Completa todos los campos", type="warning")
                return
            vault.create_entry(service_input.value, user_input.value, pass_input.value)
            service_input.value = ""
            user_input.value = ""
            pass_input.value = ""
            ui.notify("Contraseña cifrada y guardada", type="positive")
            refresh_list()

        ui.button("Guardar", on_click=on_save).classes("q-mt-sm")

    refresh_list()
