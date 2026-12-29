#!/usr/local/bin/python
# coding: utf-8
# Puente para invitar y conectar cuentas de Contratistas (/accesos/conexiones/<op>).
# invitar_conexion, revisar_invitacion, aceptar_conexion, list_conexiones y
# estado_conexion los corre un usuario de la cuenta (con JWT).
# ver_invitacion, canjear_invitacion, solicitar_cuenta y completar_invitacion corren sin sesión (account_id): los
# protege el token de la liga y la validación está en Sanic.
import sys, simplejson, lkf_addons
from middleware.auth import dispatch

OPCIONES = ("invitar_conexion", "ver_invitacion", "canjear_invitacion", "revisar_invitacion", "aceptar_conexion",
            "list_conexiones", "estado_conexion", "invitar_empresa", "reenviar_invitacion", "cancelar_invitacion",
            "list_invitaciones", "solicitar_cuenta", "completar_invitacion")


if __name__ == "__main__":
    params = simplejson.loads(sys.argv[2])
    data = dict(params.get("data", {}))
    option = data.pop("option", "")
    if option not in OPCIONES:
        sys.stdout.write(simplejson.dumps({"error": f"Option '{option}' not supported", "valid_options": list(OPCIONES)}))
    else:
        for k in ("script_name", "script_id", "account_id"):
            data.pop(k, None)
        response = dispatch(f"conexiones/{option}", module='accesos', params=data, method='post', **params)
        sys.stdout.write(simplejson.dumps(response.json()))
