#!/usr/local/bin/python
# coding: utf-8
# Puente para la sincronización entre cuentas de Contratistas: lo corre la
# OTRA cuenta (cliente o contratista) con el usuario de relación que esta
# cuenta le creó, y es el único script compartido con ese usuario. Sanic
# (/accesos/sync/<op>) valida que ese usuario tenga una Conexión Aceptada con
# la relación que manda; aquí no se valida nada.
import sys, simplejson, lkf_addons
from middleware.auth import dispatch

OPCIONES = ("ping", "contrato", "cumplimiento", "decision_documento", "aceptar_contrato", "documento",
            "pedir_contratos", "conexion_estado", "personal")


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
    exception.setdefault('title', 'Sincronización')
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
        for k in ("script_name", "script_id"):
            data.pop(k, None)
        response = dispatch(f"sync/{option}", module='accesos', params=data, method='post', **params)
        raise_for_error(response)
        sys.stdout.write(simplejson.dumps(response.json()))
