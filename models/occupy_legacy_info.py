# -*- coding: utf-8 -*-
# Copyright 2026
# License OPL-1
"""Show the legacy HR department / grade / designation of the employee on the
Occupy wizard and on the occupy contract."""
from odoo import fields, models


class OccupyWizardLegacyInfo(models.TransientModel):
    _inherit = "occupy.wizard"

    legacy_dept_code = fields.Char(related="employee_id.emp_dept_code", string="Legacy Department Code")
    legacy_dept_name = fields.Char(related="employee_id.emp_dept_name", string="Legacy Department")
    legacy_grade = fields.Char(related="employee_id.emp_grade", string="Legacy Grade")
    legacy_designation = fields.Char(related="employee_id.emp_designation", string="Legacy Designation")


class OccupyDetailsLegacyInfo(models.Model):
    _inherit = "occupy.details"

    legacy_dept_code = fields.Char(related="employee_id.emp_dept_code", string="Legacy Department Code",
                                   store=True)
    legacy_dept_name = fields.Char(related="employee_id.emp_dept_name", string="Legacy Department",
                                   store=True)
    legacy_grade = fields.Char(related="employee_id.emp_grade", string="Legacy Grade", store=True)
    legacy_designation = fields.Char(related="employee_id.emp_designation", string="Legacy Designation",
                                     store=True)
