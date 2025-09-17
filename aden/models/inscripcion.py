from odoo import models, fields

class Inscripcion(models.Model):
    _name = "aden.inscripcion"
    _description = "Permite registar que un alumno está inscrito a un programa"

    alumno_id = fields.Many2one("aden.alumno", string="Alumno")
    programa_id = fields.Many2one("aden.programa", string="Programa")

    _sql_constraints = [
        ('uniq_alumno_programa', 'unique(alumno_id, programa_id)',
         'Este alumno ya está inscripto en este programa.'),
    ]

