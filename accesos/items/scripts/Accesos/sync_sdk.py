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
            "pedir_contratos", "conexion_estado", "personal", "cuadrar_documentos")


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
        sys.stdout.write(simplejson.dumps(response.json()))
