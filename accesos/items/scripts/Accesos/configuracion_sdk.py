#!/usr/local/bin/python
# coding: utf-8
# Puente entre el script-runner de Django y las rutas /accesos/configuracion/* de
# Contratistas (CF-01 a CF-04). El front de clave10 lo llama con
# script_name="configuracion_sdk.py" + option="<nombre de la ruta>".
import sys, simplejson, lkf_addons
from middleware.auth import dispatch


def _post(end_point, payload, params):
    return dispatch(f"configuracion/{end_point}", module='accesos', params=payload, method='post', **params)


def list_requerimientos(params):
    data = params.get("data", {})
    return _post("list_requerimientos", {k: data.get(k) for k in (
        'tipo', 'ambito', 'estatus', 'search', 'limit', 'offset') if data.get(k) is not None}, params)


def get_requerimiento(params):
    data = params.get("data", {})
    return _post("get_requerimiento", {'requerimiento_id': data.get('requerimiento_id', '')}, params)


def save_requerimiento(params):
    data = params.get("data", {})
    return _post("save_requerimiento", {
        'requerimiento': data.get('requerimiento', {}),
        'requerimiento_id': data.get('requerimiento_id'),
    }, params)


def get_aplicacion_requerimiento(params):
    data = params.get("data", {})
    return _post("get_aplicacion_requerimiento", {'requerimiento_id': data.get('requerimiento_id', '')}, params)


def list_recursos(params):
    data = params.get("data", {})
    return _post("list_recursos", {k: data.get(k) for k in (
        'tipo', 'categoria', 'clase', 'estatus', 'search', 'limit', 'offset') if data.get(k) is not None}, params)


def get_recurso(params):
    data = params.get("data", {})
    return _post("get_recurso", {'recurso_id': data.get('recurso_id', '')}, params)


def save_recurso(params):
    data = params.get("data", {})
    return _post("save_recurso", {'recurso': data.get('recurso', {}), 'recurso_id': data.get('recurso_id')}, params)


def get_aplicacion_recurso(params):
    data = params.get("data", {})
    return _post("get_aplicacion_recurso", {'recurso_id': data.get('recurso_id', '')}, params)


def list_sesiones(params):
    data = params.get("data", {})
    return _post("list_sesiones", {k: data.get(k) for k in (
        'tipo', 'modalidad', 'estatus', 'desde', 'hasta', 'search', 'limit', 'offset', 'empleado_id')
        if data.get(k) is not None}, params)


def get_sesion(params):
    return _post("get_sesion", {'sesion_id': params.get("data", {}).get('sesion_id', '')}, params)


def save_sesion(params):
    data = params.get("data", {})
    return _post("save_sesion", {'sesion': data.get('sesion', {}), 'sesion_id': data.get('sesion_id')}, params)


def cancel_sesion(params):
    data = params.get("data", {})
    return _post("cancel_sesion", {'sesion_id': data.get('sesion_id', ''), 'motivo': data.get('motivo', '')}, params)


def get_participantes(params):
    return _post("get_participantes", {'sesion_id': params.get("data", {}).get('sesion_id', '')}, params)


def inscribir_participantes(params):
    data = params.get("data", {})
    return _post("inscribir_participantes", {'sesion_id': data.get('sesion_id', ''),
                                             'empleado_ids': data.get('empleado_ids', [])}, params)


def quitar_participante(params):
    data = params.get("data", {})
    return _post("quitar_participante", {'sesion_id': data.get('sesion_id', ''),
                                         'empleado_id': data.get('empleado_id', '')}, params)


def registrar_asistencia(params):
    data = params.get("data", {})
    return _post("registrar_asistencia", {'sesion_id': data.get('sesion_id', ''),
                                          'asistencias': data.get('asistencias', [])}, params)


def calificar_participante(params):
    data = params.get("data", {})
    return _post("calificar_participante", {'sesion_id': data.get('sesion_id', ''),
                                            'empleado_id': data.get('empleado_id', ''),
                                            'calificaciones': data.get('calificaciones', {})}, params)


def get_vigencia_qr(params):
    return _post("get_vigencia_qr", {}, params)


def set_vigencia_qr(params):
    # vacío = apagada (la caseta acepta el QR sin importar cuándo se generó)
    return _post("set_vigencia_qr", {'horas': params.get("data", {}).get('horas') or ""}, params)


def get_umbral_ia(params):
    return _post("get_umbral_ia", {}, params)


def get_contadores_ia(params):
    return _post("get_contadores_ia", {}, params)


def set_umbral_ia(params):
    # Vacío = apagado (la IA no aprueba sola).
    return _post("set_umbral_ia", {'umbral': params.get("data", {}).get('umbral') or ""}, params)


def save_revision_ia(params):
    data = params.get("data", {})
    return _post("save_revision_ia", {k: data.get(k) for k in ('requerimiento_id', 'criterios', 'prompt_ia')}, params)


def probar_revision_ia(params):
    data = params.get("data", {})
    return _post("probar_revision_ia", {k: data.get(k) for k in (
        'archivo', 'criterios', 'prompt_ia', 'requerimiento_id', 'nombre', 'ambito')}, params)


DISPATCHER = {
    "save_revision_ia": save_revision_ia,
    "probar_revision_ia": probar_revision_ia,
    "get_umbral_ia": get_umbral_ia,
    "get_contadores_ia": get_contadores_ia,
    "get_vigencia_qr": get_vigencia_qr,
    "set_vigencia_qr": set_vigencia_qr,
    "set_umbral_ia": set_umbral_ia,
    "get_participantes": get_participantes,
    "inscribir_participantes": inscribir_participantes,
    "quitar_participante": quitar_participante,
    "registrar_asistencia": registrar_asistencia,
    "calificar_participante": calificar_participante,
    "list_sesiones": list_sesiones,
    "get_sesion": get_sesion,
    "save_sesion": save_sesion,
    "cancel_sesion": cancel_sesion,
    "list_recursos": list_recursos,
    "get_recurso": get_recurso,
    "save_recurso": save_recurso,
    "get_aplicacion_recurso": get_aplicacion_recurso,
    "list_requerimientos": list_requerimientos,
    "get_requerimiento": get_requerimiento,
    "save_requerimiento": save_requerimiento,
    "get_aplicacion_requerimiento": get_aplicacion_requerimiento,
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
