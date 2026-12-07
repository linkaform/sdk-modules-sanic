#!/usr/local/bin/python
# coding: utf-8
# Reconocimiento facial, alta de rostros (key kiosko_facial_registro). Rutas en accesos/routes.py.
# Se comparte solo a quien tiene la key de menú (key_permits de base).
import sys, simplejson, lkf_addons
from middleware.auth import dispatch

OPTIONS = {
    'enroll': 'face/enroll',
    'enrolled': 'face/enrolled',
    'forget': 'face/forget',
    'employees': 'face/employees',
}

if __name__ == "__main__":
    params = simplejson.loads(sys.argv[2])
    data = params.get("data", {})
    option = data.get('option')
    if option not in OPTIONS:
        sys.stdout.write(simplejson.dumps({"error": f"option invalida: {option}"}))
        sys.exit(0)
    response = dispatch(OPTIONS[option], params={
        'image_b64': data.get('image_b64', ''),
        'employee_id': data.get('employee_id', ''),
        'reset': data.get('reset', False),
        'consent': data.get('consent', False),
    }, method='post', **params)
    sys.stdout.write(simplejson.dumps(response.json()))
