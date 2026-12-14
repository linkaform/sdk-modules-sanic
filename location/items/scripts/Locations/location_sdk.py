#!/usr/local/bin/python
# coding: utf-8
import sys, simplejson, lkf_addons
from middleware.auth import dispatch


def get_catalog_ubicaciones_formatted(params):
    data = params.get("data", {})
    return dispatch("get_catalog_ubicaciones_formatted", module='location', params={
        'locations': data.get('locations', []),
        'dynamic_filters': data.get('dynamic_filters', []),
        'limit': data.get('limit', 25),
        'offset': data.get('offset', 0),
        'search': data.get('search', ''),
        'search_fields': data.get('search_fields', []),
        'facets': data.get('facets', []),
    }, method='post', **params)


def get_search_fields_ubicaciones(params):
    return dispatch("get_search_fields_ubicaciones", module='location', params={}, method='get', **params)


def get_search_counts_ubicaciones(params):
    data = params.get("data", {})
    return dispatch("get_search_counts_ubicaciones", module='location', params={
        'locations': data.get('locations', []),
        'facets': data.get('facets', []),
        'candidates': data.get('candidates', []),
    }, method='post', **params)


def get_ubicacion_by_id(params):
    data = params.get("data", {})
    return dispatch("get_ubicacion_by_id", module='location', params={
        'record_id': data.get('record_id', ''),
    }, method='get', **params)


def get_empleados_by_ubicacion(params):
    data = params.get("data", {})
    return dispatch("get_empleados_by_ubicacion", module='location', params={
        'ubicacion': data.get('ubicacion', ''),
    }, method='get', **params)


def get_config_seguridad_ubicacion(params):
    data = params.get("data", {})
    return dispatch("get_config_seguridad_ubicacion", module='location', params={
        'ubicacion': data.get('ubicacion', ''),
    }, method='get', **params)


def update_config_seguridad_ubicacion(params):
    data = params.get("data", {})
    return dispatch("update_config_seguridad_ubicacion", module='location', params={
        'ubicacion': data.get('ubicacion', ''),
        'config': data.get('config', {}),
    }, method='post', **params)


def create_ubicacion(params):
    data = params.get("data", {})
    return dispatch("create_ubicacion", module='location', params={
        'nombre': data.get('nombre', ''),
        'direccion': data.get('direccion', ''),
        'colonia': data.get('colonia', ''),
        'ciudad': data.get('ciudad', ''),
        'estado': data.get('estado', ''),
        'pais': data.get('pais', ''),
        'codigo_postal': data.get('codigo_postal', ''),
        'telefono': data.get('telefono', ''),
        'email': data.get('email', ''),
        'geolocalizacion': data.get('geolocalizacion', {}),
        'contacto': data.get('contacto', ''),
    }, method='post', **params)


def update_ubicacion(params):
    data = params.get("data", {})
    payload = {
        'record_id': data.get('record_id', ''),
        'nombre_actual': data.get('nombre_actual', ''),
    }
    for key in ('nombre', 'contacto'):
        if key in data:
            payload[key] = data.get(key)
    return dispatch("update_ubicacion", module='location', params=payload, method='post', **params)


def create_contacto(params):
    data = params.get("data", {})
    return dispatch("create_contacto", module='location', params={
        'nombre': data.get('nombre', ''),
        'tipo': data.get('tipo', 'Direccion'),
        'direccion': data.get('direccion', ''),
        'colonia': data.get('colonia', ''),
        'ciudad': data.get('ciudad', ''),
        'estado': data.get('estado', ''),
        'pais': data.get('pais', ''),
        'codigo_postal': data.get('codigo_postal', ''),
        'telefono': data.get('telefono', ''),
        'email': data.get('email', ''),
        'geolocalizacion': data.get('geolocalizacion', {}),
    }, method='post', **params)


DISPATCHER = {
    "get_catalog_ubicaciones_formatted": get_catalog_ubicaciones_formatted,
    "get_search_fields_ubicaciones": get_search_fields_ubicaciones,
    "get_search_counts_ubicaciones": get_search_counts_ubicaciones,
    "get_ubicacion_by_id": get_ubicacion_by_id,
    "get_empleados_by_ubicacion": get_empleados_by_ubicacion,
    "get_config_seguridad_ubicacion": get_config_seguridad_ubicacion,
    "update_config_seguridad_ubicacion": update_config_seguridad_ubicacion,
    "create_ubicacion": create_ubicacion,
    "update_ubicacion": update_ubicacion,
    "create_contacto": create_contacto,
}

if __name__ == "__main__":
    params = simplejson.loads(sys.argv[2])
    data = params.get("data", {})
    option = data.get("option", "")
    handler = DISPATCHER.get(option)
    print('aqui....')
    if not handler:
        response = {"error": f"Option '{option}' not supported", "valid_options": list(DISPATCHER.keys())}
        sys.stdout.write(simplejson.dumps(response))
    else:
        response = handler(params)
        body = response.json()
        sys.stdout.write(simplejson.dumps(body))
