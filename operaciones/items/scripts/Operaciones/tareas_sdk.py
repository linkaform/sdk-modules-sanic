#!/usr/local/bin/python
# coding: utf-8
# Puente entre el script-runner de Django y las rutas /operaciones/* de la pantalla
# Operaciones > Tareas del front clave10 (script_name="tareas_sdk.py").
# Specs: specs/operaciones/001-base-comun-y-tareas.md y 002-modelo-y-ciclo-de-vida.md.
# Mismo patrón que users_sdk.py.
import sys, simplejson, lkf_addons
from middleware.auth import dispatch


def raise_for_error(response):
    """ Si sanic respondio un error (>= 400) se relanza como excepcion; imprimirlo
    como resultado haria que el runner lo reporte como exito. El codigo original
    (403, 409...) viaja en exception.status_code. Ver users_sdk.py. """
    if response.status_code < 400:
        return
    try:
        body = response.json()
    except ValueError:
        body = {}
    if not isinstance(body, dict):
        body = {'msg': [str(body)]}
    if isinstance(body, dict) and body.get('traceback'):
        print('--- traceback sanic [request_id=%s] HTTP %s ---\n%s' % (
            body.get('request_id'), response.status_code, body['traceback']))
    exception = body.get('exception') if isinstance(body.get('exception'), dict) else body
    exception.setdefault('title', 'Error')
    exception.setdefault('msg', [str(exception.get('error') or response.text[:300] or 'HTTP %s' % response.status_code)])
    exception.setdefault('status_code', response.status_code)
    raise Exception(simplejson.dumps({'exception': exception}))


def list_tareas(params):
    data = params.get("data", {})
    return dispatch("list_tareas", module='operaciones', params={
        'page': data.get('page', 1),
        'page_size': data.get('page_size', 20),
        'status': data.get('status'),
        'priority': data.get('priority'),
        'responsible': data.get('responsible'),
        'search': data.get('search', ''),
        'overdue': data.get('overdue'),
        'facets': data.get('facets') or [],
        'dateFrom': data.get('dateFrom', ''),
        'dateTo': data.get('dateTo', ''),
        'filterDate': data.get('filterDate', ''),
        'locations': data.get('locations') or [],
        'requests_only': data.get('requests_only'),
    }, method='post', **params)

def get_search_fields(params):
    return dispatch("get_search_fields", module='operaciones', params={}, method='get', **params)

def count_tareas(params):
    data = params.get("data", {})
    return dispatch("count_tareas", module='operaciones', params={
        'facets': data.get('facets') or [],
        'candidates': data.get('candidates') or [],
        'dateFrom': data.get('dateFrom', ''),
        'dateTo': data.get('dateTo', ''),
        'filterDate': data.get('filterDate', ''),
        'locations': data.get('locations') or [],
        'requests_only': data.get('requests_only'),
    }, method='post', **params)

def get_tarea(params):
    data = params.get("data", {})
    return dispatch("get_tarea", module='operaciones', params={
        'id': data.get('id', ''),
    }, method='post', **params)

def create_tarea(params):
    data = params.get("data", {})
    return dispatch("create_tarea", module='operaciones', params={
        'title': data.get('title', ''),
        'description': data.get('description', ''),
        'responsible': data.get('responsible'),
        'due_date': data.get('due_date', ''),
        'priority': data.get('priority', ''),
        'evidences': data.get('evidences'),
        'photos': data.get('photos'),
        'type': data.get('type', 'tarea'),
        'root_cause': data.get('root_cause', ''),
        'location': data.get('location', ''),
        'area': data.get('area', ''),
        'specialty': data.get('specialty', ''),
        'extra': data.get('extra'),
    }, method='post', **params)

def update_tarea(params):
    data = params.get("data", {})
    # Solo viajan las llaves que mando el front: una llave ausente no se toca.
    payload = {'id': data.get('id', '')}
    for key in ('title', 'description', 'responsible', 'due_date', 'priority', 'evidences', 'photos',
                'type', 'root_cause', 'location', 'area', 'specialty', 'extra', 'updated_at'):
        if key in data:
            payload[key] = data[key]
    return dispatch("update_tarea", module='operaciones', params=payload, method='post', **params)

# Acciones del ciclo de vida (spec 002), una por cambio de estatus: cada una lleva sus datos y sus
# permisos. Todas mandan el `updated_at` que leyo el front; si la tarea cambio, Sanic responde 409.

def start_tarea(params):
    data = params.get("data", {})
    return dispatch("start_tarea", module='operaciones', params={
        'id': data.get('id', ''),
        'comment': data.get('comment', ''),
        'updated_at': data.get('updated_at'),
    }, method='post', **params)

def pause_tarea(params):
    data = params.get("data", {})
    return dispatch("pause_tarea", module='operaciones', params={
        'id': data.get('id', ''),
        'wait_reason': data.get('wait_reason', ''),
        'next_review': data.get('next_review', ''),
        'comment': data.get('comment', ''),
        'updated_at': data.get('updated_at'),
    }, method='post', **params)

def resume_tarea(params):
    data = params.get("data", {})
    return dispatch("resume_tarea", module='operaciones', params={
        'id': data.get('id', ''),
        'comment': data.get('comment', ''),
        'updated_at': data.get('updated_at'),
    }, method='post', **params)

def complete_tarea(params):
    data = params.get("data", {})
    return dispatch("complete_tarea", module='operaciones', params={
        'id': data.get('id', ''),
        'comment': data.get('comment', ''),
        'closing_photos': data.get('closing_photos'),
        'closing_files': data.get('closing_files'),
        'updated_at': data.get('updated_at'),
    }, method='post', **params)

def discard_tarea(params):
    data = params.get("data", {})
    return dispatch("discard_tarea", module='operaciones', params={
        'id': data.get('id', ''),
        'discard_reason': data.get('discard_reason', ''),
        'justification': data.get('justification', ''),
        'updated_at': data.get('updated_at'),
    }, method='post', **params)

def reassign_tarea(params):
    data = params.get("data", {})
    return dispatch("reassign_tarea", module='operaciones', params={
        'id': data.get('id', ''),
        'responsible': data.get('responsible'),
        'comment': data.get('comment', ''),
        'updated_at': data.get('updated_at'),
    }, method='post', **params)

def add_comment(params):
    data = params.get("data", {})
    return dispatch("add_comment", module='operaciones', params={
        'id': data.get('id', ''),
        'text': data.get('text', ''),
        'photos': data.get('photos'),
        'files': data.get('files'),
        'updated_at': data.get('updated_at'),
    }, method='post', **params)

def get_tarea_options(params):
    return dispatch("get_tarea_options", module='operaciones', params={}, method='get', **params)


DISPATCHER = {
    "list_tareas": list_tareas,
    "count_tareas": count_tareas,
    # Contrato del buscador avanzado (src/lib/facet-search.ts en clave10).
    "get_search_fields": get_search_fields,
    "get_search_counts": count_tareas,
    "get_tarea": get_tarea,
    "create_tarea": create_tarea,
    "update_tarea": update_tarea,
    # Reemplazan al change_status de la 001.
    "start_tarea": start_tarea,
    "pause_tarea": pause_tarea,
    "resume_tarea": resume_tarea,
    "complete_tarea": complete_tarea,
    "discard_tarea": discard_tarea,
    "reassign_tarea": reassign_tarea,
    "add_comment": add_comment,
    "get_tarea_options": get_tarea_options,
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
        raise_for_error(response)
        sys.stdout.write(simplejson.dumps(response.json()))
