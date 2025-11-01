# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError


class HospitalPatientDeleteWizard(models.TransientModel):
    _name = 'hospital.patient.delete.wizard'
    _description = 'Wizard xóa bệnh nhân'

    patient_id = fields.Many2one('hospital.patient', string='Bệnh nhân', required=True)
    reason = fields.Text(string='Lý do xóa', required=True)
    confirm_delete = fields.Boolean(string='Tôi xác nhận muốn xóa bệnh nhân này', required=True)

    def action_delete_patient(self):
        """Xóa bệnh nhân sau khi xác nhận"""
        if not self.confirm_delete:
            raise UserError(_('Vui lòng xác nhận muốn xóa bệnh nhân!'))
        
        if not self.reason:
            raise UserError(_('Vui lòng nhập lý do xóa!'))
        
        # Kiểm tra trạng thái bệnh nhân
        if self.patient_id.state in ['admitted', 'in_treatment']:
            raise UserError(_('Không thể xóa bệnh nhân đang trong quá trình điều trị!'))
        
        # Lưu lý do xóa vào notes trước khi xóa
        self.patient_id.notes = f"{self.patient_id.notes or ''}\n\n[ĐÃ XÓA] Lý do: {self.reason}\nThời gian: {fields.Datetime.now()}"
        
        # Xóa bệnh nhân
        patient_name = self.patient_id.name
        self.patient_id.unlink()
        
        return {
            'type': 'ir.actions.client',
            'tag': 'reload',
        }







