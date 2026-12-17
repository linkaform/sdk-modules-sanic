#!/usr/local/bin/python
# coding: utf-8
# Reporte de accesos de clave10 (/dashboard/reportes/reporte_accesos).
# La lógica vive en lkf-sanic-apps/addons/accesos/service.py → get_reporte_accesos.
import sys, simplejson, lkf_addons
from middleware.auth import dispatch


def _as_list(value):
    if isinstance(value, list):
        return value
    return [value] if value else []

def get_accesos(params):
    # Una fila por entrada, con su salida y los datos del pase.
    data = params.get("data", {})
    return dispatch("get_reporte_accesos", params={
        'locations': _as_list(data.get('locations')),
        'date_from': data.get('date_from', ''),
        'date_to': data.get('date_to', ''),
    }, method='post', **params)

def get_detalle(params):
    # Fotos del pase y correcciones de un acceso.
    data = params.get("data", {})
    return dispatch("get_reporte_acceso_detalle", params={'record_id': data.get('record_id', '')}, method='post', **params)

def corregir(params):
    # Corrige entrada o salida, o justifica el tiempo excedido. Solo administradores.
    data = params.get("data", {})
    return dispatch("corregir_acceso", params={
        key: data.get(key, '') for key in ('record_id', 'accion', 'motivo', 'entrada', 'salida')
    }, method='post', **params)


DISPATCHER = {
    "get_accesos": get_accesos,
    "get_detalle": get_detalle,
    "corregir": corregir,
}

if __name__ == "__main__":
    params = simplejson.loads(sys.argv[2])
    data = params.get("data", {})
    option = data.get("option")
    print('..... arranca script reporte_accesos')
    handler = DISPATCHER.get(option)
    if not handler:
        response = {"error": f"Option '{option}' not supported", "valid_options": list(DISPATCHER.keys())}
        sys.stdout.write(simplejson.dumps(response))
    else:
        response = handler(params)
        body = response.json()
        sys.stdout.write(simplejson.dumps(body))
