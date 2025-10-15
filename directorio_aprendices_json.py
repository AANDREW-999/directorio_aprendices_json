from typing import List
import json
from rich.console import Console
from rich.table import Table

console = Console()


class Aprendiz:
    """
    Representa un aprendiz con sus datos personales.
    """
    def __init__(self, nombre: str, apellido: str, direccion: str, telefono: int, ficha: int) -> None:
        self.nombre = nombre
        self.apellido = apellido
        self.direccion = direccion
        self.telefono = telefono
        self.ficha = ficha

    def to_dict(self) -> dict:
        """
        Convierte el aprendiz a un diccionario.
        """
        return {
            "nombre": self.nombre,
            "apellido": self.apellido,
            "direccion": self.direccion,
            "telefono": self.telefono,
            "ficha": self.ficha
        }

    @staticmethod
    def from_dict(data: dict) -> "Aprendiz":
        """
        Crea un aprendiz a partir de un diccionario.
        """
        return Aprendiz(
            nombre=data["nombre"],
            apellido=data["apellido"],
            direccion=data["direccion"],
            telefono=int(data["telefono"]),
            ficha=int(data["ficha"])
        )


class DirectorioAprendices:
    """
    Gestiona el directorio de aprendices usando un archivo JSON.
    """
    def __init__(self, archivo: str = "aprendices.json") -> None:
        self.archivo = archivo
        self.aprendices: List[Aprendiz] = self.cargar_aprendices()

    def cargar_aprendices(self) -> List[Aprendiz]:
        """
        Carga los aprendices desde el archivo JSON.
        """
        try:
            with open(self.archivo, "r", encoding="utf-8") as f:
                data = json.load(f)
                return [Aprendiz.from_dict(item) for item in data]
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def guardar_aprendices(self) -> None:
        """
        Guarda los aprendices en el archivo JSON.
        """
        with open(self.archivo, "w", encoding="utf-8") as f:
            json.dump([a.to_dict() for a in self.aprendices], f, ensure_ascii=False, indent=4)

    def crear_aprendiz(self, aprendiz: Aprendiz) -> None:
        """
        Agrega un nuevo aprendiz al directorio.
        """
        self.aprendices.append(aprendiz)
        self.guardar_aprendices()

    def leer_aprendices(self) -> List[Aprendiz]:
        """
        Devuelve la lista de aprendices.
        """
        return self.aprendices

    def actualizar_aprendiz(self, indice: int, aprendiz: Aprendiz) -> bool:
        """
        Actualiza los datos de un aprendiz por índice.
        """
        if 0 <= indice < len(self.aprendices):
            self.aprendices[indice] = aprendiz
            self.guardar_aprendices()
            return True
        return False

    def eliminar_aprendiz(self, indice: int) -> bool:
        """
        Elimina un aprendiz por índice.
        """
        if 0 <= indice < len(self.aprendices):
            del self.aprendices[indice]
            self.guardar_aprendices()
            return True
        return False

    def mostrar_aprendices(self) -> None:
        """
        Muestra los aprendices en una tabla bonita usando rich.
        """
        table = Table(title="Directorio de Aprendices")
        table.add_column("Índice", style="cyan", justify="right")
        table.add_column("Nombre", style="magenta")
        table.add_column("Apellido", style="magenta")
        table.add_column("Dirección", style="green")
        table.add_column("Teléfono", style="yellow")
        table.add_column("Ficha", style="blue")

        for idx, a in enumerate(self.aprendices):
            table.add_row(
                str(idx),
                a.nombre,
                a.apellido,
                a.direccion,
                str(a.telefono),
                str(a.ficha)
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

def menu() -> None:
    """
    Muestra el menú principal y permite al usuario gestionar aprendices.
    """
    directorio = DirectorioAprendices()
    while True:
        console.clear()
        console.rule("[bold green]🌟 Menú Directorio de Aprendices 🌟[/bold green]")
        console.print("[bold cyan]1.[/bold cyan] [yellow]Mostrar aprendices[/yellow]")
        console.print("[bold cyan]2.[/bold cyan] [yellow]Agregar aprendiz[/yellow]")
        console.print("[bold cyan]3.[/bold cyan] [yellow]Actualizar aprendiz[/yellow]")
        console.print("[bold cyan]4.[/bold cyan] [yellow]Eliminar aprendiz[/yellow]")
        console.print("[bold cyan]5.[/bold cyan] [yellow]Salir[/yellow]")
        opcion = console.input("[bold magenta]Seleccione una opción:[/bold magenta] ")

        if opcion == "1":
            console.clear()
            directorio.mostrar_aprendices()
            console.input("[bold blue]Presione Enter para continuar...[/bold blue]")
        elif opcion == "2":
            console.clear()
            console.print("[bold green]📝 Agregar nuevo aprendiz[/bold green]")
            nombre = solicitar_texto("Nombre")
            apellido = solicitar_texto("Apellido")
            direccion = solicitar_texto("Dirección")
            telefono = solicitar_entero("Teléfono (solo números)")
            ficha = solicitar_entero("Ficha (solo números)")
            aprendiz = Aprendiz(nombre, apellido, direccion, telefono, ficha)
            directorio.crear_aprendiz(aprendiz)
            console.print("[bold green]✅ Aprendiz agregado correctamente.[/bold green]")
            console.input("[bold blue]Presione Enter para continuar...[/bold blue]")
        elif opcion == "3":
            console.clear()
            console.print("[bold yellow]🔄 Actualizar aprendiz[/bold yellow]")
            directorio.mostrar_aprendices()
            if not directorio.aprendices:
                console.print("[bold red]❌ No hay aprendices para actualizar.[/bold red]")
                console.input("[bold blue]Presione Enter para continuar...[/bold blue]")
                continue
            indice = solicitar_entero("Ingrese el índice del aprendiz a actualizar")
            if 0 <= indice < len(directorio.aprendices):
                nombre = solicitar_texto("Nuevo nombre")
                apellido = solicitar_texto("Nuevo apellido")
                direccion = solicitar_texto("Nueva dirección")
                telefono = solicitar_entero("Nuevo teléfono (solo números)")
                ficha = solicitar_entero("Nueva ficha (solo números)")
                aprendiz = Aprendiz(nombre, apellido, direccion, telefono, ficha)
                if directorio.actualizar_aprendiz(indice, aprendiz):
                    console.print("[bold green]✅ Aprendiz actualizado correctamente.[/bold green]")
                else:
                    console.print("[bold red]❌ No se pudo actualizar el aprendiz.[/bold red]")
            else:
                console.print("[bold red]❌ Índice inválido. Por favor seleccione un índice válido.[/bold red]")
            console.input("[bold blue]Presione Enter para continuar...[/bold blue]")
        elif opcion == "4":
            console.clear()
            console.print("[bold red]🗑️ Eliminar aprendiz[/bold red]")
            directorio.mostrar_aprendices()
            if not directorio.aprendices:
                console.print("[bold red]❌ No hay aprendices para eliminar.[/bold red]")
                console.input("[bold blue]Presione Enter para continuar...[/bold blue]")
                continue
            indice = solicitar_entero("Ingrese el índice del aprendiz a eliminar")
            if 0 <= indice < len(directorio.aprendices):
                if directorio.eliminar_aprendiz(indice):
                    console.print("[bold green]✅ Aprendiz eliminado correctamente.[/bold green]")
                else:
                    console.print("[bold red]❌ No se pudo eliminar el aprendiz.[/bold red]")
            else:
                console.print("[bold red]❌ Índice inválido. Por favor seleccione un índice válido.[/bold red]")
            console.input("[bold blue]Presione Enter para continuar...[/bold blue]")
        elif opcion == "5":
            console.print("[bold blue]👋 ¡Hasta luego![/bold blue]")
            break
        else:
            console.print("[bold red]Opción inválida, intente de nuevo.[/bold red]")
            console.input("[bold blue]Presione Enter para continuar...[/bold blue]")

if __name__ == "__main__":
    menu()
