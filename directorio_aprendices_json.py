import json
from typing import List, Dict
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

# Archivo JSON donde se almacenan los aprendices
ARCHIVO_JSON = "aprendices.json"

def cargar_aprendices() -> List[Dict]:
    """
    Carga los aprendices desde el archivo JSON.
    """
    try:
        with open(ARCHIVO_JSON, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def guardar_aprendices(aprendices: List[Dict]) -> None:
    """
    Guarda los aprendices en el archivo JSON.
    """
    with open(ARCHIVO_JSON, "w", encoding="utf-8") as f:
        json.dump(aprendices, f, ensure_ascii=False, indent=4)

def mostrar_aprendices(aprendices: List[Dict]) -> None:
    """
    Muestra los aprendices en una tabla bonita usando rich.
    """
    if not aprendices:
        console.print(Panel("[bold red]❌ No hay aprendices registrados.[/bold red]", title="Información", style="red"))
        return

    table = Table(title="📋 [bold green]Directorio de Aprendices[/bold green]")
    table.add_column("Índice", style="cyan", justify="right")
    table.add_column("Nombre", style="magenta")
    table.add_column("Apellido", style="magenta")
    table.add_column("Dirección", style="green")
    table.add_column("Teléfono", style="yellow")
    table.add_column("Ficha", style="blue")

    for idx, aprendiz in enumerate(aprendices):
        table.add_row(
            str(idx),
            aprendiz["nombre"],
            aprendiz["apellido"],
            aprendiz["direccion"],
            str(aprendiz["telefono"]),
            str(aprendiz["ficha"])
        )
    console.print(table)

def solicitar_entero(mensaje: str) -> int:
    """
    Solicita un número entero al usuario con validación y decoración Rich.
    """
    while True:
        valor = console.input(f"[bold yellow]{mensaje}[/bold yellow] ")
        if valor.isdigit():
            return int(valor)
        console.print("[bold red]❌ Entrada inválida. Debe ser un número entero.[/bold red]")

def solicitar_texto(mensaje: str) -> str:
    """
    Solicita un texto no vacío al usuario con decoración Rich.
    """
    while True:
        valor = console.input(f"[bold yellow]{mensaje}[/bold yellow] ").strip()
        if valor:
            return valor
        console.print("[bold red]❌ Entrada inválida. No puede estar vacío.[/bold red]")

def agregar_aprendiz(aprendices: List[Dict]) -> None:
    """
    Agrega un nuevo aprendiz al directorio.
    """
    console.print(Panel("[bold green]📝 Agregar nuevo aprendiz[/bold green]", title="Agregar", style="green"))
    nombre = solicitar_texto("Nombre")
    apellido = solicitar_texto("Apellido")
    direccion = solicitar_texto("Dirección")
    telefono = solicitar_entero("Teléfono (solo números)")
    ficha = solicitar_entero("Ficha (solo números)")
    aprendiz = {
        "nombre": nombre,
        "apellido": apellido,
        "direccion": direccion,
        "telefono": telefono,
        "ficha": ficha
    }
    aprendices.append(aprendiz)
    guardar_aprendices(aprendices)
    console.print("[bold green]✅ Aprendiz agregado correctamente.[/bold green]")

def actualizar_aprendiz(aprendices: List[Dict]) -> None:
    """
    Actualiza los datos de un aprendiz por índice.
    """
    console.print(Panel("[bold yellow]🔄 Actualizar aprendiz[/bold yellow]", title="Actualizar", style="yellow"))
    mostrar_aprendices(aprendices)
    if not aprendices:
        return
    indice = solicitar_entero("Ingrese el índice del aprendiz a actualizar")
    if 0 <= indice < len(aprendices):
        nombre = solicitar_texto("Nuevo nombre")
        apellido = solicitar_texto("Nuevo apellido")
        direccion = solicitar_texto("Nueva dirección")
        telefono = solicitar_entero("Nuevo teléfono (solo números)")
        ficha = solicitar_entero("Nueva ficha (solo números)")
        aprendices[indice] = {
            "nombre": nombre,
            "apellido": apellido,
            "direccion": direccion,
            "telefono": telefono,
            "ficha": ficha
        }
        guardar_aprendices(aprendices)
        console.print("[bold green]✅ Aprendiz actualizado correctamente.[/bold green]")
    else:
        console.print("[bold red]❌ Índice inválido. Por favor seleccione un índice válido.[/bold red]")

def eliminar_aprendiz(aprendices: List[Dict]) -> None:
    """
    Elimina un aprendiz por índice.
    """
    console.print(Panel("[bold red]🗑️ Eliminar aprendiz[/bold red]", title="Eliminar", style="red"))
    mostrar_aprendices(aprendices)
    if not aprendices:
        return
    indice = solicitar_entero("Ingrese el índice del aprendiz a eliminar")
    if 0 <= indice < len(aprendices):
        del aprendices[indice]
        guardar_aprendices(aprendices)
        console.print("[bold green]✅ Aprendiz eliminado correctamente.[/bold green]")
    else:
        console.print("[bold red]❌ Índice inválido. Por favor seleccione un índice válido.[/bold red]")

def menu() -> None:
    """
    Muestra el menú principal y permite al usuario gestionar aprendices.
    """
    aprendices = cargar_aprendices()
    while True:
        console.clear()
        console.rule("[bold green]🌟 Menú Directorio de Aprendices 🌟[/bold green]")
        console.print(Panel(
            "[bold cyan]1.[/bold cyan] [yellow]Mostrar aprendices[/yellow]\n"
            "[bold cyan]2.[/bold cyan] [yellow]Agregar aprendiz[/yellow]\n"
            "[bold cyan]3.[/bold cyan] [yellow]Actualizar aprendiz[/yellow]\n"
            "[bold cyan]4.[/bold cyan] [yellow]Eliminar aprendiz[/yellow]\n"
            "[bold cyan]5.[/bold cyan] [yellow]Salir[/yellow]",
            title="Opciones", style="blue"
        ))
        opcion = console.input("[bold magenta]Seleccione una opción:[/bold magenta] ")

        if opcion == "1":
            console.clear()
            mostrar_aprendices(aprendices)
            console.input("[bold blue]Presione Enter para continuar...[/bold blue]")
        elif opcion == "2":
            console.clear()
            agregar_aprendiz(aprendices)
            console.input("[bold blue]Presione Enter para continuar...[/bold blue]")
        elif opcion == "3":
            console.clear()
            actualizar_aprendiz(aprendices)
            console.input("[bold blue]Presione Enter para continuar...[/bold blue]")
        elif opcion == "4":
            console.clear()
            eliminar_aprendiz(aprendices)
            console.input("[bold blue]Presione Enter para continuar...[/bold blue]")
        elif opcion == "5":
            console.print(Panel("[bold blue]👋 ¡Hasta luego![/bold blue]", title="Salir", style="blue"))
            break
        else:
            console.print("[bold red]❌ Opción inválida, intente de nuevo.[/bold red]")
            console.input("[bold blue]Presione Enter para continuar...[/bold blue]")

if __name__ == "__main__":
    menu()
