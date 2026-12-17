#!/usr/local/bin/python
# coding: utf-8
# Reporte de fallas de clave10 (/dashboard/reportes/reporte_fallas).
# La lógica vive en lkf-sanic-apps/addons/accesos/service.py → get_reporte_fallas.
import sys, simplejson, lkf_addons
from middleware.auth import dispatch


def _as_list(value):
    if isinstance(value, list):
        return value
    return [value] if value else []

def get_fallas(params):
    # Una fila por falla, con la fecha en que se reportó y en la que se resolvió.
    data = params.get("data", {})
    return dispatch("get_reporte_fallas", params={
        'locations': _as_list(data.get('locations')),
        'date_from': data.get('date_from', ''),
        'date_to': data.get('date_to', ''),
    }, method='post', **params)


DISPATCHER = {
    "get_fallas": get_fallas,
}

if __name__ == "__main__":
    params = simplejson.loads(sys.argv[2])
    data = params.get("data", {})
    option = data.get("option")
    print('..... arranca script reporte_fallas')
    handler = DISPATCHER.get(option)
    if not handler:
        response = {"error": f"Option '{option}' not supported", "valid_options": list(DISPATCHER.keys())}
        sys.stdout.write(simplejson.dumps(response))
    else:
        response = handler(params)
        body = response.json()
        sys.stdout.write(simplejson.dumps(body))
