# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request
import json


class SmartParkingController(http.Controller):

    @http.route('/smart_parking/dashboard', type='http', auth='user', website=True)
    def dashboard(self, **kwargs):
        """Renderiza el dashboard de Smart Parking"""
        return request.render('smart_parking.dashboard_template', {})

    @http.route('/smart_parking/get_status', type='json', auth='user')
    def get_parking_status(self, **kwargs):
        """API para obtener el estado de todos los espacios"""
        parking_model = request.env['parking.spot']
        data = parking_model.get_parking_status()
        return data

    @http.route('/smart_parking/get_vehicles', type='json', auth='user')
    def get_vehicles(self, **kwargs):
        """API para obtener vehículos activos"""
        vehicle_model = request.env['parking.vehicle']
        data = vehicle_model.get_current_vehicles_summary()
        return data

    @http.route('/smart_parking/simulate', type='json', auth='user')
    def simulate_sensors(self, **kwargs):
        """API para simular los sensores"""
        parking_model = request.env['parking.spot']
        parking_model.simulate_all_sensors()
        return {'status': 'success'}
