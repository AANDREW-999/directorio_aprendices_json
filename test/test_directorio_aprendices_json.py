import os
import pytest
from directorio_aprendices_json import Aprendiz, DirectorioAprendices

TEST_FILE = "test_aprendices.json"

@pytest.fixture
def directorio():
    # Limpia el archivo antes de cada prueba
    if os.path.exists(TEST_FILE):
        os.remove(TEST_FILE)
    return DirectorioAprendices(archivo=TEST_FILE)

def test_crear_leer_aprendiz(directorio):
    aprendiz = Aprendiz("Ana", "Lopez", "Calle 1", 123456, 1001)
    directorio.crear_aprendiz(aprendiz)
    aprendices = directorio.leer_aprendices()
    assert len(aprendices) == 1
    assert aprendices[0].nombre == "Ana"

def test_actualizar_aprendiz(directorio):
    aprendiz = Aprendiz("Ana", "Lopez", "Calle 1", 123456, 1001)
    directorio.crear_aprendiz(aprendiz)
    nuevo = Aprendiz("Ana", "Lopez", "Calle 2", 654321, 1002)
    actualizado = directorio.actualizar_aprendiz(0, nuevo)
    assert actualizado
    assert directorio.leer_aprendices()[0].direccion == "Calle 2"

def test_leer_aprendices_vacio(directorio):
    aprendices = directorio.leer_aprendices()
    assert len(aprendices) == 0

def test_leer_aprendices_multiple(directorio):
    aprendiz1 = Aprendiz("Ana", "Lopez", "Calle 1", 123456, 1001)
    aprendiz2 = Aprendiz("Juan", "Perez", "Calle 2", 654321, 1002)
    directorio.crear_aprendiz(aprendiz1)
    directorio.crear_aprendiz(aprendiz2)
    aprendices = directorio.leer_aprendices()
    assert len(aprendices) == 2

def test_eliminar_aprendiz(directorio):
    aprendiz = Aprendiz("Ana", "Lopez", "Calle 1", 123456, 1001)
    directorio.crear_aprendiz(aprendiz)
    eliminado = directorio.eliminar_aprendiz(0)
    assert eliminado
    assert len(directorio.leer_aprendices()) == 0
