# -*- coding: utf-8 -*-
from odoo import models, fields, api
from datetime import datetime, timedelta

class ParkingVehicle(models.Model):
    _name = 'parking.vehicle'
    _description = 'Vehículo Estacionado'
    _order = 'entry_time desc'

    name = fields.Char('Referencia', compute='_compute_name', store=True)
    license_plate = fields.Char('Placa del Vehículo', required=True)
    parking_spot_id = fields.Many2one('parking.spot', string='Espacio de Estacionamiento',
                                      required=True, ondelete='cascade')

    entry_time = fields.Datetime('Hora de Entrada', required=True, default=fields.Datetime.now)
    exit_time = fields.Datetime('Hora de Salida')

    # Campos computados
    is_parked = fields.Boolean('Actualmente Estacionado', compute='_compute_is_parked',
                               store=True)
    parked_duration = fields.Char('Tiempo Estacionado', compute='_compute_parked_duration')
    parked_hours = fields.Float('Horas Estacionado', compute='_compute_parked_hours', store=False)

    # Información adicional
    floor = fields.Integer('Piso', related='parking_spot_id.floor', store=True, readonly=True)
    spot_number = fields.Integer('Número de Espacio', related='parking_spot_id.spot_number',
                                 store=True, readonly=True)

    @api.depends('license_plate', 'entry_time')
    def _compute_name(self):
        for record in self:
            if record.entry_time:
                date_str = fields.Datetime.to_string(record.entry_time)
                record.name = f'{record.license_plate} - {date_str}'
            else:
                record.name = record.license_plate

    @api.depends('exit_time')
    def _compute_is_parked(self):
        for record in self:
            record.is_parked = not record.exit_time

    @api.depends('entry_time', 'exit_time')
    def _compute_parked_duration(self):
        for record in self:
            if not record.entry_time:
                record.parked_duration = '0h 0m'
                continue

            if record.exit_time:
                delta = record.exit_time - record.entry_time
            else:
                delta = fields.Datetime.now() - record.entry_time

            hours = int(delta.total_seconds() // 3600)
            minutes = int((delta.total_seconds() % 3600) // 60)
            record.parked_duration = f'{hours}h {minutes}m'

    @api.depends('entry_time', 'exit_time')
    def _compute_parked_hours(self):
        for record in self:
            if not record.entry_time:
                record.parked_hours = 0.0
                continue

            if record.exit_time:
                delta = record.exit_time - record.entry_time
            else:
                delta = fields.Datetime.now() - record.entry_time

            record.parked_hours = delta.total_seconds() / 3600

    @api.model
    def create(self, vals):
        """Al crear un vehículo, actualizar el estado del espacio"""
        vehicle = super(ParkingVehicle, self).create(vals)
        if vehicle.parking_spot_id:
            vehicle.parking_spot_id.write({
                'state': 'occupied',
                'is_occupied': True,
                'last_sensor_update': fields.Datetime.now()
            })
        return vehicle

    def write(self, vals):
        """Al salir un vehículo, actualizar el estado del espacio"""
        res = super(ParkingVehicle, self).write(vals)
        if 'exit_time' in vals and vals['exit_time']:
            for record in self:
                if record.parking_spot_id:
                    # Verificar si hay otros vehículos activos en este espacio
                    other_vehicles = self.search([
                        ('parking_spot_id', '=', record.parking_spot_id.id),
                        ('exit_time', '=', False),
                        ('id', '!=', record.id)
                    ])
                    if not other_vehicles:
                        record.parking_spot_id.write({
                            'state': 'available',
                            'is_occupied': False,
                            'last_sensor_update': fields.Datetime.now()
                        })
        return res

    @api.model
    def get_current_vehicles_summary(self):
        """Retorna resumen de vehículos actualmente estacionados"""
        vehicles = self.search([('exit_time', '=', False)])
        result = []
        for vehicle in vehicles:
            result.append({
                'id': vehicle.id,
                'license_plate': vehicle.license_plate,
                'floor': vehicle.floor,
                'spot_number': vehicle.spot_number,
                'spot_name': vehicle.parking_spot_id.name,
                'entry_time': vehicle.entry_time.strftime('%Y-%m-%d %H:%M:%S') if vehicle.entry_time else '',
                'parked_duration': vehicle.parked_duration,
                'parked_hours': round(vehicle.parked_hours, 2)
            })
        return result
