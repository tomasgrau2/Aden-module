from odoo import http
from odoo.http import request

class ProgramaController(http.Controller):

    @http.route('/aden/programa/<int:programa_id>/alumnos', type='http', auth='public', methods=['GET'])
    def alumnos(self, programa_id):
        alumnos = request.env['aden.alumno'].sudo()    
        domain = [('inscripcion_ids.programa_id', '=', int(programa_id))]
        recs = alumnos.search(domain)
        alumnos_list = []
        for alumno in recs:
            alumnos_list.append({
                'nombre': alumno.name,
                'apellido': alumno.apellido,
                'legajo': alumno.nro_legajo,
                'fecha_nacimiento': alumno.fecha_nacimiento,
                'email': alumno.email,
                'telefono': alumno.telefono,
                'pais': (
                    {'id': alumno.pais_id.id, 'nombre': alumno.pais_id.name}
                ),
            })
        return request.make_json_response(alumnos_list)






