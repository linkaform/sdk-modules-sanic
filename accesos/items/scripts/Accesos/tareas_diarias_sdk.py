#!/usr/local/bin/python
# coding: utf-8
# Proceso diario de la cuenta: lo llama un solo cron y no lleva parámetros. Qué
# tareas corre se define en Sanic (accesos/tareas_diarias.py). Sanic responde de
# inmediato y sigue atrás: el resultado queda en su log, con [tareas_diarias].
import sys, simplejson, lkf_addons
from middleware.auth import dispatch

if __name__ == "__main__":
    params = simplejson.loads(sys.argv[2])
    response = dispatch("tareas_diarias", module='accesos', params={}, method='post', **params)
    sys.stdout.write(simplejson.dumps(response.json()))
