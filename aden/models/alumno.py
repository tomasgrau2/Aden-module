from odoo import models, fields

class Alumno(models.Model):
    _name = "aden.alumno"
    _description = "Alumno de ADEN"

    name = fields.Char(required=True)
    apellido = fields.Char(required=True)
    fecha_nacimiento = fields.Date()
    nro_legajo = fields.Char(required=True)
    email = fields.Char()
    telefono = fields.Char()
    direccion = fields.Text()
    pais_id = fields.Many2one("res.country", string="País")

    inscripcion_ids = fields.One2many("aden.inscripcion", "alumno_id", string="Inscripciones")
    