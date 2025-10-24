/* Smart Parking Dashboard - JavaScript Standalone */
/* No depende de módulos de Odoo, usa jQuery y AJAX directo */

(function() {
    'use strict';

    console.log('Smart Parking JS cargado');

    // Esperar a que el DOM esté listo
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }

    function init() {
        console.log('DOM listo, iniciando Smart Parking');
        checkForDashboard();
    }

    function checkForDashboard() {
        // Intentar encontrar el dashboard cada segundo
        var attempts = 0;
        var maxAttempts = 30;

        var interval = setInterval(function() {
            attempts++;

            var dashboard = document.querySelector('.o_parking_dashboard');
            if (dashboard) {
                console.log('Dashboard encontrado!');
                clearInterval(interval);
                startDashboard();
            } else if (attempts >= maxAttempts) {
                console.log('Dashboard no encontrado después de ' + attempts + ' intentos');
                clearInterval(interval);
            }
        }, 1000);
    }

    function startDashboard() {
        console.log('Iniciando Smart Parking Dashboard');

        // Cargar datos iniciales
        loadAllData();

        // Configurar auto-refresh cada 30 segundos
        setInterval(function() {
            if (document.querySelector('.o_parking_dashboard')) {
                loadAllData();
            }
        }, 30000);
    }

    function loadAllData() {
        console.log('Cargando todos los datos...');
        loadParkingStatus();
        loadVehicles();
    }

    function loadParkingStatus() {
        console.log('Llamando a get_parking_status...');

        fetch('/web/dataset/call_kw', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                jsonrpc: '2.0',
                method: 'call',
                params: {
                    model: 'parking.spot',
                    method: 'get_parking_status',
                    args: [],
                    kwargs: {}
                },
                id: Math.floor(Math.random() * 1000000)
            })
        })
        .then(response => response.json())
        .then(result => {
            if (result.error) {
                console.error('Error RPC:', result.error);
                return;
            }

            console.log('Datos recibidos:', result.result);
            renderParkingFloors(result.result);
            updateSummary(result.result.summary);
        })
        .catch(error => {
            console.error('Error cargando espacios:', error);
        });
    }

    function loadVehicles() {
        console.log('Llamando a get_current_vehicles_summary...');

        fetch('/web/dataset/call_kw', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                jsonrpc: '2.0',
                method: 'call',
                params: {
                    model: 'parking.vehicle',
                    method: 'get_current_vehicles_summary',
                    args: [],
                    kwargs: {}
                },
                id: Math.floor(Math.random() * 1000000)
            })
        })
        .then(response => response.json())
        .then(result => {
            if (result.error) {
                console.error('Error RPC:', result.error);
                return;
            }

            console.log('Vehículos recibidos:', result.result);
            renderVehiclesTable(result.result);
        })
        .catch(error => {
            console.error('Error cargando vehículos:', error);
        });
    }

    function renderParkingFloors(data) {
        console.log('Renderizando pisos...');

        for (var floor in data.floors) {
            var floorData = data.floors[floor];
            var floorContainer = document.getElementById('floor_' + floor);

            console.log('Piso ' + floor + ':', floorData.length, 'espacios');

            if (!floorContainer) {
                console.warn('Contenedor no encontrado para piso ' + floor);
                continue;
            }

            floorContainer.innerHTML = '';

            var floorAvailable = 0;
            var floorOccupied = 0;

            floorData.forEach(function(spot) {
                if (spot.state === 'available') floorAvailable++;
                if (spot.state === 'occupied') floorOccupied++;

                var spotDiv = document.createElement('div');
                spotDiv.className = 'parking_spot ' + spot.state;
                spotDiv.setAttribute('data-spot-id', spot.id);

                // Icono
                var icon = document.createElement('div');
                icon.className = 'car_icon';
                icon.innerHTML = spot.state === 'occupied' ? '🚗' : '🅿️';

                // Número
                var number = document.createElement('div');
                number.className = 'spot_number';
                number.textContent = spot.spot_number;

                // Estado
                var stateDiv = document.createElement('div');
                stateDiv.className = 'spot_state';
                var stateText = {
                    'available': 'Libre',
                    'occupied': 'Ocupado',
                    'maintenance': 'Mant.'
                };
                stateDiv.textContent = stateText[spot.state] || spot.state;

                // Info tooltip
                var info = document.createElement('div');
                info.className = 'spot_info';
                var infoText = spot.name + '<br>' + spot.sensor_id;
                if (spot.vehicle) {
                    infoText += '<br>Placa: ' + spot.vehicle.license_plate;
                    infoText += '<br>Tiempo: ' + spot.vehicle.parked_time;
                }
                info.innerHTML = infoText;

                spotDiv.appendChild(icon);
                spotDiv.appendChild(number);
                spotDiv.appendChild(stateDiv);
                spotDiv.appendChild(info);

                floorContainer.appendChild(spotDiv);
            });

            // Actualizar badges
            var availableBadge = document.getElementById('floor' + floor + '_available');
            var occupiedBadge = document.getElementById('floor' + floor + '_occupied');
            if (availableBadge) availableBadge.textContent = floorAvailable;
            if (occupiedBadge) occupiedBadge.textContent = floorOccupied;

            console.log('Piso ' + floor + ' OK: ' + floorAvailable + ' disponibles, ' + floorOccupied + ' ocupados');
        }
    }

    function updateSummary(summary) {
        var availableEl = document.getElementById('available_count');
        var occupiedEl = document.getElementById('occupied_count');
        var maintenanceEl = document.getElementById('maintenance_count');
        var totalEl = document.getElementById('total_count');

        if (availableEl) availableEl.textContent = summary.available || 0;
        if (occupiedEl) occupiedEl.textContent = summary.occupied || 0;
        if (maintenanceEl) maintenanceEl.textContent = summary.maintenance || 0;
        if (totalEl) totalEl.textContent = summary.total || 0;

        console.log('Resumen actualizado:', summary);
    }

    function renderVehiclesTable(vehicles) {
        var tbody = document.getElementById('vehicles_table_body');

        if (!tbody) {
            console.warn('Tabla de vehículos no encontrada');
            return;
        }

        tbody.innerHTML = '';

        if (!vehicles || vehicles.length === 0) {
            tbody.innerHTML = '<tr><td colspan="5" class="text-center text-muted">No hay vehículos estacionados</td></tr>';
            return;
        }

        vehicles.forEach(function(vehicle) {
            var row = document.createElement('tr');
            row.innerHTML =
                '<td><strong>' + vehicle.license_plate + '</strong></td>' +
                '<td>Piso ' + vehicle.floor + '</td>' +
                '<td>' + vehicle.spot_number + '</td>' +
                '<td>' + vehicle.entry_time + '</td>' +
                '<td><span class="badge badge-info">' + vehicle.parked_duration + '</span></td>';
            tbody.appendChild(row);
        });

        console.log('Tabla OK:', vehicles.length, 'vehículos');
    }

})();
