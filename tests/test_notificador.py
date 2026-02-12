import pytest
from src.notificador.logic import NotificadorEmail,NotificadorSMS, difundir_alerta

def test_difundir_alerta_exito():
    """
    Prueba que el conteo de exitos sea correcto.
    """
    servicios:list= [
        NotificadorEmail("correo@correo.com"),
        NotificadorSMS("3001234567")
    ]
    resultado =difundir_alerta("Clase de codigo limpio",servicios)
    assert resultado == 2

def test_notificador_email_invalido():
    """
    Prueba el fallo de validacion de un email.
    """
    email_fail = NotificadorEmail("correo_sin_arroba")
    assert email_fail.enviar("test") is False

def test_notificador_sms_invalido():
    """
    Prueba el fallo de validacion de un numero no numerico.
    """ 
    sms_fail = NotificadorSMS("abc1234")
    assert sms_fail.enviar("test") is False