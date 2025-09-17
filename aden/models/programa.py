from odoo import models, fields

class Programa(models.Model):
    _name = "aden.programa"
    _description = "Programa de ADEN"

    name = fields.Char(required=True, string="Programa")
    descripcion = fields.Text(string="Descripción")

    inscripcion_ids = fields.One2many("aden.inscripcion", "programa_id",string="Inscripciones")