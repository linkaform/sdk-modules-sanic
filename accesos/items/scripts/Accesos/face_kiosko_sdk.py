#!/usr/local/bin/python
# coding: utf-8
# Reconocimiento facial, lado del kiosko (key kiosko_facial). Rutas en accesos/routes.py.
# Se comparte solo a quien tiene la key de menú (key_permits de base).
import sys, simplejson, lkf_addons
from middleware.auth import dispatch

OPTIONS = {
    'detect': 'face/detect',
    'identify': 'face/identify',
    'turno': 'face/turno',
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
        'location': data.get('location', ''),
        'area': data.get('area', ''),
        'token': data.get('token', ''),
        'roles': data.get('roles') or [],  # roles elegidos al iniciar turno (option turno)
    }, method='post', **params)
    sys.stdout.write(simplejson.dumps(response.json()))
