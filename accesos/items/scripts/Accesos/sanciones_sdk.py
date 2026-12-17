#!/usr/local/bin/python
# coding: utf-8
# Puente entre el script-runner de Django y las rutas /accesos/sanciones/* de
# Contratistas (Sanciones de empleados y contratistas, R-07 y ME-05). El front de
# clave10 lo llama con script_name="sanciones_sdk.py" + option="<nombre de la ruta>".
import sys, simplejson, lkf_addons
from middleware.auth import dispatch


def _post(end_point, payload, params):
    return dispatch(f"sanciones/{end_point}", module='accesos', params=payload, method='post', **params)


# option -> claves de data que se mandan a la ruta (mismo nombre).
OPCIONES = {
    "get_opciones_sancion": (),
    "list_sanciones": ("empleado_id", "relacion_id", "sujeto_tipo", "estatus", "search", "limit", "offset"),
    "get_sancion": ("sancion_id",),
    "save_sancion": ("sancion", "sancion_id"),
    "comment_sancion": ("sancion_id", "texto", "evidencias"),
    "delete_sancion": ("sancion_id",),
    "imprimir_acta": ("sancion_id",),
}


def _handler(option, claves):
    def run(params):
        data = params.get("data", {})
        return _post(option, {k: data.get(k) for k in claves if data.get(k) is not None}, params)
    return run


DISPATCHER = {option: _handler(option, claves) for option, claves in OPCIONES.items()}


if __name__ == "__main__":
    params = simplejson.loads(sys.argv[2])
    data = params.get("data", {})
    option = data.get("option", "")
    handler = DISPATCHER.get(option)
    if not handler:
        response = {"error": f"Option '{option}' not supported", "valid_options": list(DISPATCHER.keys())}
        sys.stdout.write(simplejson.dumps(response))
    else:
        response = handler(params)
        sys.stdout.write(simplejson.dumps(response.json()))
