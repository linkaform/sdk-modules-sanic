#!/usr/local/bin/python
# coding: utf-8
# Puente entre el script-runner de Django y las rutas /accesos/relaciones/* de
# Contratistas (R-01, MX-05-B y MX-03-B). El front de clave10 lo llama con
# script_name="relaciones_sdk.py" + option="<nombre de la ruta>".
import sys, simplejson, lkf_addons
from middleware.auth import dispatch


def _post(end_point, payload, params):
    return dispatch(f"relaciones/{end_point}", module='accesos', params=payload, method='post', **params)


def list_relaciones(params):
    data = params.get("data", {})
    return _post("list_relaciones", {
        'direccion': data.get('direccion'),
        'estatus': data.get('estatus'),
        'search': data.get('search', ''),
        'limit': data.get('limit', 25),
        'offset': data.get('offset', 0),
    }, params)


def get_relacion(params):
    data = params.get("data", {})
    return _post("get_relacion", {'relacion_id': data.get('relacion_id', '')}, params)


def create_relacion(params):
    data = params.get("data", {})
    return _post("create_relacion", {'relacion': data.get('relacion', {})}, params)


def update_relacion(params):
    data = params.get("data", {})
    return _post("update_relacion", {
        'relacion_id': data.get('relacion_id', ''),
        'cambios': data.get('cambios', {}),
    }, params)


def change_status_relacion(params):
    data = params.get("data", {})
    return _post("change_status_relacion", {
        'relacion_id': data.get('relacion_id', ''),
        'estatus': data.get('estatus'),
    }, params)


def get_arbol_relacion(params):
    data = params.get("data", {})
    return _post("get_arbol_relacion", {'relacion_id': data.get('relacion_id', '')}, params)


def get_asignacion_requerimientos(params):
    data = params.get("data", {})
    return _post("get_asignacion_requerimientos", {k: data.get(k) for k in (
        'search', 'estatus', 'requerimiento_ids', 'limit', 'offset') if data.get(k) is not None}, params)


def save_asignacion_requerimientos(params):
    data = params.get("data", {})
    return _post("save_asignacion_requerimientos", {'asignaciones': data.get('asignaciones', [])}, params)


def get_incumplimientos(params):
    data = params.get("data", {})
    return _post("get_incumplimientos", {k: data.get(k) for k in (
        'relacion_ids', 'requerimiento_id') if data.get(k) is not None}, params)


def notificar_incumplimientos(params):
    data = params.get("data", {})
    return _post("notificar_incumplimientos", {k: data.get(k) for k in (
        'relacion_ids', 'motivo', 'requerimiento_id') if data.get(k) is not None}, params)


def get_equivalencias(params):
    return _post("get_equivalencias", {'relacion_id': params.get("data", {}).get('relacion_id', '')}, params)


def save_equivalencias(params):
    data = params.get("data", {})
    return _post("save_equivalencias", {
        'relacion_id': data.get('relacion_id', ''), 'filas': data.get('filas', [])}, params)


DISPATCHER = {
    "get_equivalencias": get_equivalencias,
    "save_equivalencias": save_equivalencias,
    "get_incumplimientos": get_incumplimientos,
    "notificar_incumplimientos": notificar_incumplimientos,
    "get_asignacion_requerimientos": get_asignacion_requerimientos,
    "save_asignacion_requerimientos": save_asignacion_requerimientos,
    "get_arbol_relacion": get_arbol_relacion,
    "list_relaciones": list_relaciones,
    "get_relacion": get_relacion,
    "create_relacion": create_relacion,
    "update_relacion": update_relacion,
    "change_status_relacion": change_status_relacion,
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
