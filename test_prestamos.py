"""Tests de prestamos.py. Ejecútalos con: python -m pytest

Estos tests de prestar() y dias_de_atraso() son el modelo: un test por cada
regla del docstring. Escribe los de devolver(), calcular_multa() y renovar()
con el mismo estilo, antes de implementar cada función.
"""

from datetime import date

import pytest

from prestamos import calcular_multa, devolver, dias_de_atraso, prestar, renovar

HOY = date(2026, 11, 2)


def prestamo(id_, libro_id, usuario, devuelto=None):
    """Arma un préstamo de ejemplo para los tests."""
    return {
        "id": id_,
        "libro_id": libro_id,
        "usuario": usuario,
        "fecha_prestamo": date(2026, 10, 20),
        "fecha_limite": date(2026, 11, 3),
        "devuelto": devuelto,
        "renovado": False,
    }


def test_prestar_devuelve_el_prestamo_y_lo_pone_al_final():
    prestamos = [prestamo(1, "L1", "Ana Quispe")]
    nuevo = prestar(prestamos, "L2", "Carlos Huamán", HOY)
    assert nuevo == {
        "id": 2,
        "libro_id": "L2",
        "usuario": "Carlos Huamán",
        "fecha_prestamo": HOY,
        "fecha_limite": date(2026, 11, 16),
        "devuelto": None,
        "renovado": False,
    }
    assert prestamos[-1] == nuevo
    assert len(prestamos) == 2


def test_prestar_quita_los_espacios_del_usuario():
    prestamos = []
    nuevo = prestar(prestamos, "L1", "   Ana Quispe  ", HOY)
    assert nuevo["usuario"] == "Ana Quispe"


def test_prestar_usuario_vacio_da_error():
    prestamos = []
    with pytest.raises(ValueError, match="El usuario no puede estar vacío"):
        prestar(prestamos, "L1", "    ", HOY)
    assert prestamos == []


def test_prestar_libro_ya_prestado_da_error():
    prestamos = [prestamo(1, "L7", "Ana Quispe")]
    with pytest.raises(ValueError, match="El libro L7 ya está prestado"):
        prestar(prestamos, "L7", "Carlos Huamán", HOY)
    assert len(prestamos) == 1


def test_prestar_un_libro_devuelto_se_puede_volver_a_prestar():
    prestamos = [prestamo(1, "L7", "Ana Quispe", devuelto=date(2026, 11, 1))]
    nuevo = prestar(prestamos, "L7", "Carlos Huamán", HOY)
    assert nuevo["id"] == 2


def test_prestar_usuario_con_3_prestamos_activos_da_error():
    prestamos = [
        prestamo(1, "L1", "Ana Quispe"),
        prestamo(2, "L2", "Ana Quispe"),
        prestamo(3, "L3", "Ana Quispe"),
    ]
    with pytest.raises(ValueError, match="El usuario ya tiene 3 préstamos activos"):
        prestar(prestamos, "L4", "Ana Quispe", HOY)
    assert len(prestamos) == 3


def test_prestar_en_lista_vacia_usa_el_id_1():
    prestamos = []
    nuevo = prestar(prestamos, "L1", "Ana Quispe", HOY)
    assert nuevo["id"] == 1


def test_prestar_usa_el_id_mas_alto_mas_uno():
    # Los préstamos 2, 3 y 4 se borraron del registro: el id nuevo no debe repetir ninguno.
    prestamos = [
        prestamo(1, "L1", "Ana Quispe"),
        prestamo(5, "L5", "Carlos Huamán"),
    ]
    nuevo = prestar(prestamos, "L9", "Rosa Condori", HOY)
    assert nuevo["id"] == 6


def test_dias_de_atraso_devuelto_un_dia_antes_es_0():
    assert dias_de_atraso(date(2026, 11, 10), date(2026, 11, 9)) == 0


def test_dias_de_atraso_devuelto_una_semana_antes_es_0():
    assert dias_de_atraso(date(2026, 11, 10), date(2026, 11, 3)) == 0


def test_devolver_guarda_la_fecha_y_devuelve_el_prestamo():
    prestamos = [prestamo(1, "L1", "Ana Quispe"), prestamo(2, "L2", "Carlos Huamán")]
    fecha = date(2026, 11, 10)
    resultado = devolver(prestamos, 2, fecha)
    assert resultado is prestamos[1]
    assert resultado["devuelto"] == fecha
    assert prestamos[0]["devuelto"] is None


def test_devolver_busca_por_id_no_por_posicion():
    prestamos = [
        prestamo(1, "L1", "Ana Quispe"),
        prestamo(5, "L5", "Rosa Condori"),
        prestamo(9, "L9", "Diego Flores"),
    ]
    fecha = date(2026, 11, 11)
    resultado = devolver(prestamos, 5, fecha)
    assert resultado["id"] == 5
    assert prestamos[1]["devuelto"] == fecha
    assert prestamos[2]["devuelto"] is None


def test_devolver_id_inexistente_da_error():
    prestamos = [prestamo(1, "L1", "Ana Quispe")]
    with pytest.raises(ValueError, match="No existe el préstamo 7"):
        devolver(prestamos, 7, date(2026, 11, 10))
    assert prestamos[0]["devuelto"] is None


def test_devolver_prestamo_ya_devuelto_da_error():
    fecha_original = date(2026, 11, 1)
    prestamos = [prestamo(1, "L1", "Ana Quispe", devuelto=fecha_original)]
    with pytest.raises(ValueError, match="El préstamo 1 ya fue devuelto"):
        devolver(prestamos, 1, date(2026, 11, 10))
    assert prestamos[0]["devuelto"] == fecha_original


def test_dias_de_atraso_devuelto_en_la_fecha_limite_es_0():
    assert dias_de_atraso(date(2026, 11, 10), date(2026, 11, 10)) == 0


def test_dias_de_atraso_devuelto_un_dia_despues_es_1():
    assert dias_de_atraso(date(2026, 11, 10), date(2026, 11, 11)) == 1


def test_dias_de_atraso_devuelto_una_semana_despues_es_7():
    assert dias_de_atraso(date(2026, 11, 10), date(2026, 11, 17)) == 7


def test_calcular_multa_sin_devolver_da_error():
    prestamo_sin_devolver = prestamo(7, "L7", "Ana Quispe")
    with pytest.raises(ValueError, match="El préstamo 7 no ha sido devuelto"):
        calcular_multa(prestamo_sin_devolver)


def test_calcular_multa_devuelto_en_la_fecha_limite_es_0():
    prestamo_a_tiempo = prestamo(1, "L1", "Ana Quispe", devuelto=date(2026, 11, 3))
    assert calcular_multa(prestamo_a_tiempo) == 0


def test_calcular_multa_devuelto_antes_de_la_fecha_limite_es_0():
    prestamo_adelantado = prestamo(1, "L1", "Ana Quispe", devuelto=date(2026, 11, 1))
    assert calcular_multa(prestamo_adelantado) == 0


def test_calcular_multa_un_dia_de_atraso_es_50_centimos():
    prestamo_atrasado = prestamo(1, "L1", "Ana Quispe", devuelto=date(2026, 11, 4))
    assert calcular_multa(prestamo_atrasado) == 50


def test_calcular_multa_diez_dias_de_atraso_es_500_centimos():
    prestamo_atrasado = prestamo(1, "L1", "Ana Quispe", devuelto=date(2026, 11, 13))
    assert calcular_multa(prestamo_atrasado) == 500


def test_calcular_multa_19_dias_de_atraso_es_950_centimos():
    prestamo_atrasado = prestamo(1, "L1", "Ana Quispe", devuelto=date(2026, 11, 22))
    assert calcular_multa(prestamo_atrasado) == 950


def test_calcular_multa_20_dias_de_atraso_llega_al_tope_de_1000_centimos():
    prestamo_atrasado = prestamo(1, "L1", "Ana Quispe", devuelto=date(2026, 11, 23))
    assert calcular_multa(prestamo_atrasado) == 1000


def test_calcular_multa_21_dias_de_atraso_no_supera_el_tope_de_1000_centimos():
    prestamo_atrasado = prestamo(1, "L1", "Ana Quispe", devuelto=date(2026, 11, 24))
    assert calcular_multa(prestamo_atrasado) == 1000


def test_renovar_suma_7_dias_a_la_fecha_limite_y_marca_renovado():
    prestamos = [prestamo(1, "L1", "Ana Quispe")]
    resultado = renovar(prestamos, 1, date(2026, 11, 2))
    assert resultado is prestamos[0]
    assert resultado["fecha_limite"] == date(2026, 11, 10)
    assert resultado["renovado"] is True


def test_renovar_id_inexistente_da_error():
    prestamos = [prestamo(1, "L1", "Ana Quispe")]
    with pytest.raises(ValueError, match="No existe el préstamo 7"):
        renovar(prestamos, 7, date(2026, 11, 2))
    assert prestamos[0]["renovado"] is False


def test_renovar_prestamo_ya_devuelto_da_error():
    prestamos = [prestamo(1, "L1", "Ana Quispe", devuelto=date(2026, 11, 1))]
    with pytest.raises(ValueError, match="El préstamo 1 ya fue devuelto"):
        renovar(prestamos, 1, date(2026, 11, 2))
    assert prestamos[0]["fecha_limite"] == date(2026, 11, 3)


def test_renovar_prestamo_ya_renovado_da_error():
    prestamo_renovado = prestamo(1, "L1", "Ana Quispe")
    prestamo_renovado["renovado"] = True
    prestamos = [prestamo_renovado]
    with pytest.raises(ValueError, match="El préstamo 1 ya se renovó una vez"):
        renovar(prestamos, 1, date(2026, 11, 2))
    assert prestamos[0]["fecha_limite"] == date(2026, 11, 3)


def test_renovar_prestamo_vencido_da_error():
    prestamos = [prestamo(1, "L1", "Ana Quispe")]
    with pytest.raises(ValueError, match="El préstamo 1 está vencido y no se puede renovar"):
        renovar(prestamos, 1, date(2026, 11, 4))
    assert prestamos[0]["fecha_limite"] == date(2026, 11, 3)
    assert prestamos[0]["renovado"] is False
