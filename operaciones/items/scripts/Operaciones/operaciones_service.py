# -*- coding: utf-8 -*-
# Tareas de la cuenta Chubb: la clase genérica más las solicitudes de apoyo de Seguridad
# (spec operaciones-013): Investigación, Otro, Análisis de zona y Análisis carretero, con sus
# campos propios. routes.py de Operaciones la carga en lugar de la genérica cuando existe este
# archivo en los scripts de la cuenta (`lkfaddons install -m operaciones -i scripts`).
#
# La forma Tareas de Chubb (modules/operaciones/items/forms/Operaciones/tareas.xml) trae los
# mismos ObjectIds que usa `fields`, y su Configuración de Tareas el grupo "Tipos habilitados".
from lkf_addons.operaciones.app import Tareas as TareasBase


class Tareas(TareasBase):

    # Ids de los campos propios (la llave es la de EXTRA_FIELDS) en la forma Tareas de Chubb.
    fields = {
        **TareasBase.fields,
        'occurrence_state':      '6b1b95c5a34ac746015a2b1e',
        'claim':                 '6b1b95c5a34ac746015a2b1f',
        'affected':              '6b1b95c5a34ac746015a2b20',
        'origin_state':          '6b1b95c5a34ac746015a2b21',
        'destination_state':     '6b1b95c5a34ac746015a2b22',
        'trip_start':            '6b1b95c5a34ac746015a2b23',
        'trip_end':              '6b1b95c5a34ac746015a2b24',
        'trip_reason':           '6b1b95c5a34ac746015a2b25',
    }

    # Los 32 estados de México. Es la única lista: el XML de los tres campos de estado sale de ella
    # y una prueba compara las dos. Lo que se guarda es el nombre del estado.
    ESTADOS = (
        'Aguascalientes', 'Baja California', 'Baja California Sur', 'Campeche', 'Chiapas',
        'Chihuahua', 'Ciudad de México', 'Coahuila', 'Colima', 'Durango', 'Estado de México',
        'Guanajuato', 'Guerrero', 'Hidalgo', 'Jalisco', 'Michoacán', 'Morelos', 'Nayarit',
        'Nuevo León', 'Oaxaca', 'Puebla', 'Querétaro', 'Quintana Roo', 'San Luis Potosí',
        'Sinaloa', 'Sonora', 'Tabasco', 'Tamaulipas', 'Tlaxcala', 'Veracruz', 'Yucatán',
        'Zacatecas',
    )
    STATE_OPTIONS = [(name, name) for name in ESTADOS]
    TRIP_REASONS = [('trabajo', 'Trabajo'), ('personal', 'Personal'), ('otro', 'Otro')]
    ANALYSIS_TYPES = ('analisis_zona', 'analisis_carretero')
    FIELDSETS = {
        'investigation': ('occurrence_state', 'claim', 'affected'),
        'trip': ('origin_state', 'destination_state', 'trip_start', 'trip_end', 'trip_reason'),
    }
    EXTRA_FIELDS = {
        'occurrence_state': {'label': 'Estado de ocurrencia', 'noun': 'El estado de ocurrencia',
                             'type': 'select', 'options': STATE_OPTIONS, 'source': 'states', 'facet': 'state',
                             'required': ('investigacion',)},
        'claim': {'label': 'Siniestro', 'noun': 'El siniestro', 'type': 'text', 'required': ('investigacion',)},
        'affected': {'label': 'Afectado', 'noun': 'El afectado', 'type': 'text', 'required': ()},
        'origin_state': {'label': 'Estado origen', 'noun': 'El estado de origen', 'type': 'select',
                         'options': STATE_OPTIONS, 'source': 'states', 'facet': 'state',
                         'required': ANALYSIS_TYPES},
        'destination_state': {'label': 'Estado destino', 'noun': 'El estado de destino', 'type': 'select',
                              'options': STATE_OPTIONS, 'source': 'states', 'facet': 'state',
                              'required': ANALYSIS_TYPES},
        'trip_start': {'label': 'Fecha inicio de viaje', 'noun': 'La fecha de inicio del viaje', 'type': 'date',
                       'required': ANALYSIS_TYPES},
        'trip_end': {'label': 'Fecha término de viaje', 'noun': 'La fecha de término del viaje', 'type': 'date',
                     'required': ANALYSIS_TYPES},
        'trip_reason': {'label': 'Motivo de viaje', 'noun': 'El motivo del viaje', 'type': 'radio',
                        'options': TRIP_REASONS, 'required': ANALYSIS_TYPES},
    }
    TYPE_REGISTRY = {
        **TareasBase.TYPE_REGISTRY,
        'investigacion': {'label': 'Investigación', 'request': True, 'fieldset': 'investigation',
                          'title': 'Investigación · {claim} · {office}'},
        'otro': {'label': 'Otro', 'request': True, 'fieldset': 'investigation',
                 'title': 'Solicitud de apoyo · {office}'},
        'analisis_zona': {'label': 'Análisis de zona', 'request': True, 'fieldset': 'trip',
                          'title': 'Análisis de zona · {origin_state} → {destination_state}'},
        'analisis_carretero': {'label': 'Análisis carretero', 'request': True, 'fieldset': 'trip',
                               'title': 'Análisis carretero · {origin_state} → {destination_state}'},
    }

    # Lo que la clase genérica calcula al definirse a partir de las tablas de arriba: aquí se
    # vuelve a calcular con las de Chubb (una subclase no ve cambiar el valor ya calculado).
    TYPES = [(key, t['label']) for key, t in TYPE_REGISTRY.items() if not t['request']]
    EDIT_LABELS = {**TareasBase.EDIT_LABELS,
                   **{key: field['label'] for key, field in EXTRA_FIELDS.items()}}
    FACET_KEYS = TareasBase.BASE_FACET_KEYS + tuple(sorted({f['facet'] for f in EXTRA_FIELDS.values()
                                                            if f.get('facet')}))

    def _check_extra(self, values):
        """ La fecha de término del viaje no puede ser anterior a la de inicio. """
        if values.get('trip_start') and values.get('trip_end') and values['trip_end'] < values['trip_start']:
            self._fail('La fecha de término del viaje no puede ser anterior a la de inicio.')
