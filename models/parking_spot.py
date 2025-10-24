# -*- coding: utf-8 -*-
from odoo import models, fields, api
import random

class ParkingSpot(models.Model):
    _name = 'parking.spot'
    _description = 'Espacio de Estacionamiento'
    _order = 'floor, spot_number'

    name = fields.Char('Nombre', compute='_compute_name', store=True)
    floor = fields.Integer('Piso', required=True, default=1)
    spot_number = fields.Integer('Número de Espacio', required=True)
    is_occupied = fields.Boolean('Ocupado', default=False)
    state = fields.Selection([
        ('available', 'Disponible'),
        ('occupied', 'Ocupado'),
        ('maintenance', 'Mantenimiento')
    ], string='Estado', default='available', required=True)

    # Relación con vehículo actual
    current_vehicle_id = fields.Many2one('parking.vehicle', string='Vehículo Actual',
                                         compute='_compute_current_vehicle', store=False)

    # Posición para el layout 2D
    position_x = fields.Integer('Posición X', help='Posición X en el plano 2D')
    position_y = fields.Integer('Posición Y', help='Posición Y en el plano 2D')

    # Información del sensor
    sensor_id = fields.Char('ID del Sensor', compute='_compute_sensor_id', store=True)
    last_sensor_update = fields.Datetime('Última actualización del sensor')

    @api.depends('floor', 'spot_number')
    def _compute_name(self):
        for record in self:
            record.name = f'Piso {record.floor} - Espacio {record.spot_number:02d}'

    @api.depends('floor', 'spot_number')
    def _compute_sensor_id(self):
        for record in self:
            record.sensor_id = f'SENSOR-P{record.floor}-S{record.spot_number:02d}'

    def _compute_current_vehicle(self):
        for record in self:
            vehicle = self.env['parking.vehicle'].search([
                ('parking_spot_id', '=', record.id),
                ('exit_time', '=', False)
            ], limit=1)
            record.current_vehicle_id = vehicle.id if vehicle else False

    def action_simulate_sensor_change(self):
        """Simula cambios aleatorios en los sensores"""
        for record in self:
            # Cambio aleatorio de estado
            if random.random() > 0.5:
                if record.state == 'available':
                    record.state = 'occupied'
                    record.is_occupied = True
                    record._create_random_vehicle()
                else:
                    record.state = 'available'
                    record.is_occupied = False
                    record._exit_current_vehicle()
            record.last_sensor_update = fields.Datetime.now()
        return True

    def _create_random_vehicle(self):
        """Crea un vehículo aleatorio en este espacio"""
        self.ensure_one()
        # Generar placa aleatoria
        letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        plate = f'{random.choice(letters)}{random.choice(letters)}{random.choice(letters)}-{random.randint(100, 999)}'

        self.env['parking.vehicle'].create({
            'license_plate': plate,
            'parking_spot_id': self.id,
            'entry_time': fields.Datetime.now(),
        })

    def _exit_current_vehicle(self):
        """Marca la salida del vehículo actual"""
        self.ensure_one()
        vehicle = self.env['parking.vehicle'].search([
            ('parking_spot_id', '=', self.id),
            ('exit_time', '=', False)
        ], limit=1)
        if vehicle:
            vehicle.write({'exit_time': fields.Datetime.now()})

    @api.model
    def action_simulate_all_sensors(self):
        """Acción para el botón de simular sensores en el dashboard"""
        self.simulate_all_sensors()
        # Recargar la vista actual
        return {
            'type': 'ir.actions.client',
            'tag': 'reload',
        }

    @api.model
    def simulate_all_sensors(self):
        """Simula todos los sensores del estacionamiento"""
        # Primero asegurar que existan espacios
        self.ensure_parking_spots_exist()

        spots = self.search([('state', '!=', 'maintenance')])

        if not spots:
            # Intentar inicializar datos demo
            self.initialize_demo_data()
            spots = self.search([('state', '!=', 'maintenance')])

        for spot in spots:
            try:
                if random.random() > 0.7:  # 30% de probabilidad de cambio
                    spot.action_simulate_sensor_change()
            except Exception as e:
                # Continuar con el siguiente espacio si hay error
                continue

        return True

    @api.model
    def get_parking_status(self):
        """Retorna el estado actual de todos los espacios"""
        spots = self.search([])
        result = {
            'floors': {},
            'summary': {
                'total': len(spots),
                'available': 0,
                'occupied': 0,
                'maintenance': 0
            }
        }

        for spot in spots:
            floor = spot.floor
            if floor not in result['floors']:
                result['floors'][floor] = []

            spot_data = {
                'id': spot.id,
                'name': spot.name,
                'spot_number': spot.spot_number,
                'state': spot.state,
                'position_x': spot.position_x,
                'position_y': spot.position_y,
                'sensor_id': spot.sensor_id,
            }

            if spot.current_vehicle_id:
                spot_data['vehicle'] = {
                    'license_plate': spot.current_vehicle_id.license_plate,
                    'parked_time': spot.current_vehicle_id.parked_duration
                }

            result['floors'][floor].append(spot_data)
            result['summary'][spot.state] += 1

        return result

    @api.model
    def ensure_parking_spots_exist(self):
        """Asegura que existan los 60 espacios de parqueo (3 pisos x 20 espacios)"""
        existing_spots = self.search([])

        if len(existing_spots) >= 60:
            return True  # Ya existen los espacios

        # Crear los 60 espacios
        for floor in range(1, 4):  # Pisos 1, 2, 3
            for spot_num in range(1, 21):  # Espacios 1-20
                # Verificar si ya existe
                existing = self.search([
                    ('floor', '=', floor),
                    ('spot_number', '=', spot_num)
                ], limit=1)

                if not existing:
                    # Calcular posición en grid (5 columnas x 4 filas)
                    position_x = ((spot_num - 1) % 5) + 1
                    position_y = ((spot_num - 1) // 5) + 1

                    self.create({
                        'floor': floor,
                        'spot_number': spot_num,
                        'position_x': position_x,
                        'position_y': position_y,
                        'state': 'available',
                        'is_occupied': False,
                    })

        return True

    @api.model
    def initialize_demo_data(self):
        """Inicializa datos demo con vehículos aleatorios"""
        # Primero asegurar que existan los espacios
        self.ensure_parking_spots_exist()

        spots = self.search([])

        # Limpiar datos existentes de vehículos
        self.env['parking.vehicle'].search([]).unlink()

        # Poner todos los espacios como disponibles
        spots.write({'state': 'available', 'is_occupied': False})

        # Simular algunos espacios ocupados (aproximadamente 40%)
        num_occupied = int(len(spots) * 0.4)
        occupied_spots = random.sample(list(spots), num_occupied)

        for spot in occupied_spots:
            spot.state = 'occupied'
            spot.is_occupied = True
            spot._create_random_vehicle()

        # Poner algunos en mantenimiento (aproximadamente 5%)
        available_spots = spots.filtered(lambda s: s.state == 'available')
        num_maintenance = int(len(available_spots) * 0.05)
        if num_maintenance > 0:
            maintenance_spots = random.sample(list(available_spots), num_maintenance)
            for spot in maintenance_spots:
                spot.state = 'maintenance'

        return True
