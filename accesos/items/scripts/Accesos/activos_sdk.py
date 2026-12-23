#!/usr/local/bin/python
# coding: utf-8
# Puente entre el script-runner de Django y las rutas /accesos/activos/* de
# Contratistas (Mi Empresa · Activos y mantenimientos, ME-08-B). El front de
# clave10 lo llama con script_name="activos_sdk.py" + option="<nombre de la ruta>".
import sys, simplejson, lkf_addons
from middleware.auth import dispatch


def _post(end_point, payload, params):
    return dispatch(f"activos/{end_point}", module='accesos', params=payload, method='post', **params)


# option -> claves de data que se mandan a la ruta (mismo nombre).
OPCIONES = {
    "get_opciones_activo": (),
    "list_activos": ("clase", "disponible", "estado", "inventario", "ubicacion", "mantenimiento_desde",
                     "mantenimiento_hasta", "search", "limit", "offset"),
    "get_activo": ("activo_id",),
    "create_activo": ("activo",),
    "update_activo": ("activo_id", "cambios"),
    "change_estado_activo": ("activo_id", "estado"),
    "delete_activo": ("activo_id",),
    "list_concesiones_activo": ("activo_id",),
    "ligar_activos_contrato": ("contrato_id", "equipo_id", "activo_ids"),
    "analizar_foto_activo": ("archivo",),
    "list_mantenimientos": ("activo_id",),
    "save_mantenimiento": ("mantenimiento", "mantenimiento_id"),
    "change_status_mantenimiento": ("mantenimiento_id", "estatus", "comentario", "evidencias"),
    "delete_mantenimiento": ("mantenimiento_id",),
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
