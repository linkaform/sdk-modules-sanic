#!/usr/local/bin/python
# coding: utf-8
# Puente para invitar y conectar cuentas de Contratistas (/accesos/conexiones/<op>).
# invitar_conexion, revisar_invitacion, aceptar_conexion, list_conexiones y
# estado_conexion los corre un usuario de la cuenta (con JWT).
# ver_invitacion y canjear_invitacion los corre la OTRA cuenta sin sesión (account_id): los
# protege el token de la liga y la validación está en Sanic.
import sys, simplejson, lkf_addons
from middleware.auth import dispatch

OPCIONES = ("invitar_conexion", "ver_invitacion", "canjear_invitacion", "revisar_invitacion", "aceptar_conexion",
            "list_conexiones", "estado_conexion")


def raise_for_error(response):
    """ Si sanic respondio un error (>= 400) se relanza como excepcion, para que el
    runner regrese success false y la otra cuenta reciba el motivo. """
    if response.status_code < 400:
        return
    try:
        body = response.json()
    except ValueError:
        body = {}
    if not isinstance(body, dict):
        body = {'msg': [str(body)]}
    exception = body.get('exception') if isinstance(body.get('exception'), dict) else body
    exception.setdefault('title', 'Conexiones')
    exception.setdefault('msg', [str(exception.get('error') or response.text[:300] or 'HTTP %s' % response.status_code)])
    exception.setdefault('status_code', response.status_code)
    raise Exception(simplejson.dumps({'exception': exception}))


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
        raise_for_error(response)
        sys.stdout.write(simplejson.dumps(response.json()))
