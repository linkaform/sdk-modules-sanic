#!/usr/local/bin/python
# coding: utf-8
# Puente entre el script-runner de Django y las rutas /accesos/cumplimiento/* de
# Contratistas (ME-15 y ME-07-B). El front de clave10 lo llama con
# script_name="cumplimiento_sdk.py" + option="<nombre de la ruta>".
import sys, simplejson, lkf_addons
from middleware.auth import dispatch


def _post(end_point, payload, params):
    return dispatch(f"cumplimiento/{end_point}", module='accesos', params=payload, method='post', **params)


def list_cumplimiento(params):
    data = params.get("data", {})
    return _post("list_cumplimiento", {
        'relacion_id': data.get('relacion_id'),
        'contrato_id': data.get('contrato_id'),
        'sujeto_tipo': data.get('sujeto_tipo'),
        'empleado_id': data.get('empleado_id'),
        'anio': data.get('anio'),
    }, params)


def set_estado_cumplimiento(params):
    data = params.get("data", {})
    return _post("set_estado_cumplimiento", {
        'cumplimiento_id': data.get('cumplimiento_id', ''),
        'estado': data.get('estado'),
        'motivo': data.get('motivo', ''),
    }, params)


def recalcular_cumplimiento(params):
    data = params.get("data", {})
    return _post("recalcular_cumplimiento", {
        'contrato_id': data.get('contrato_id'),
        'relacion_id': data.get('relacion_id'),
    }, params)


def get_cumplimiento_documental(params):
    data = params.get("data", {})
    return _post("get_cumplimiento_documental", {'anio': data.get('anio')}, params)


def get_periodo_cumplimiento(params):
    data = params.get("data", {})
    return _post("get_periodo_cumplimiento", {
        'requerimiento_id': data.get('requerimiento_id', ''),
        'periodo_clave': data.get('periodo_clave'),
    }, params)


def subir_acuse(params):
    data = params.get("data", {})
    return _post("subir_acuse", {'acuse': data.get('acuse', {})}, params)


def generar_cumplimiento(params):
    data = params.get("data", {})
    return _post("generar_cumplimiento", {
        'requerimiento_id': data.get('requerimiento_id', ''),
        'periodo_clave': data.get('periodo_clave'),
    }, params)


def descargar_cumplimiento(params):
    data = params.get("data", {})
    return _post("descargar_cumplimiento", {'anio': data.get('anio'), 'pestanas': data.get('pestanas')}, params)


def get_resumen_cumplimiento(params):
    data = params.get("data", {})
    return _post("get_resumen_cumplimiento", {'limit': data.get('limit', 50)}, params)


DISPATCHER = {
    "get_cumplimiento_documental": get_cumplimiento_documental,
    "get_periodo_cumplimiento": get_periodo_cumplimiento,
    "subir_acuse": subir_acuse,
    "generar_cumplimiento": generar_cumplimiento,
    "descargar_cumplimiento": descargar_cumplimiento,
    "get_resumen_cumplimiento": get_resumen_cumplimiento,
    "list_cumplimiento": list_cumplimiento,
    "set_estado_cumplimiento": set_estado_cumplimiento,
    "recalcular_cumplimiento": recalcular_cumplimiento,
}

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
