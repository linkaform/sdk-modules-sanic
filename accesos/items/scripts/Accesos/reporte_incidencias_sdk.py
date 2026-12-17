#!/usr/local/bin/python
# coding: utf-8
# Reporte de incidencias de clave10 (/dashboard/reportes/reporte_incidencias).
# La lógica vive en lkf-sanic-apps/addons/accesos/service.py → get_reporte_incidencias.
import sys, simplejson, lkf_addons
from middleware.auth import dispatch


def _as_list(value):
    if isinstance(value, list):
        return value
    return [value] if value else []

def get_incidencias(params):
    # Una fila por incidencia, ya con fechas, catálogos, involucrados y afectaciones resueltos.
    data = params.get("data", {})
    return dispatch("get_reporte_incidencias", params={
        'locations': _as_list(data.get('locations')),
        'date_from': data.get('date_from', ''),
        'date_to': data.get('date_to', ''),
    }, method='post', **params)


DISPATCHER = {
    "get_incidencias": get_incidencias,
}

if __name__ == "__main__":
    params = simplejson.loads(sys.argv[2])
    data = params.get("data", {})
    option = data.get("option")
    print('..... arranca script reporte_incidencias')
    handler = DISPATCHER.get(option)
    if not handler:
        response = {"error": f"Option '{option}' not supported", "valid_options": list(DISPATCHER.keys())}
        sys.stdout.write(simplejson.dumps(response))
    else:
        response = handler(params)
        body = response.json()
        sys.stdout.write(simplejson.dumps(body))
