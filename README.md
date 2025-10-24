# 🅿️ Smart Parking - Sistema Inteligente de Estacionamiento

Módulo de Odoo 17 para gestión y monitoreo de estacionamiento inteligente con visualización en tiempo real.

![Odoo Version](https://img.shields.io/badge/Odoo-17.0-blue)
![License](https://img.shields.io/badge/License-LGPL--3-green)
![Status](https://img.shields.io/badge/Status-Funcional-success)

## Características

- **3 Pisos de Estacionamiento**: 20 espacios por piso (60 espacios totales)
- **Visualización 2D**: Plano interactivo con iconos de estado
  - 🟢 Verde: Disponible
  - 🔴 Rojo: Ocupado
  - 🟡 Amarillo: Mantenimiento
- **Dashboard en Tiempo Real**: Auto-actualización cada 30 segundos
- **Seguimiento de Vehículos**: Registro de placas, tiempos de entrada/salida
- **Simulación de Sensores IoT**: Para pruebas y demostraciones

## Instalación

1. Copiar el módulo a la carpeta de addons
2. Actualizar la lista de aplicaciones en Odoo
3. Buscar "Smart Parking" e instalar

## Uso

### Dashboard Principal
- Acceder a: **Smart Parking > Dashboard**
- Visualizar estado de todos los pisos
- Ver resumen de espacios disponibles/ocupados
- Tabla con vehículos actualmente estacionados

### Simular Sensores
- Click en el botón "🔄 Simular Sensores" en el dashboard
- O ejecutar manualmente desde: **Smart Parking > Espacios > Simular Cambio de Sensor**

### Gestión de Espacios
- **Smart Parking > Espacios**: Ver y administrar todos los espacios
- Estados: Disponible, Ocupado, Mantenimiento

### Gestión de Vehículos
- **Smart Parking > Vehículos > Activos**: Vehículos actualmente estacionados
- **Smart Parking > Vehículos > Historial**: Histórico completo

## Modelos

### parking.spot (Espacio de Estacionamiento)
- Piso (1, 2, 3)
- Número de espacio (1-20)
- Estado (disponible, ocupado, mantenimiento)
- Posición X, Y para visualización 2D
- ID del sensor
- Relación con vehículo actual

### parking.vehicle (Vehículo Estacionado)
- Placa del vehículo
- Espacio asignado
- Hora de entrada/salida
- Tiempo estacionado (calculado automáticamente)

## API y Métodos

### parking.spot
- `get_parking_status()`: Retorna estado completo de todos los espacios
- `simulate_all_sensors()`: Simula cambios aleatorios en todos los sensores
- `action_simulate_sensor_change()`: Simula cambio en un espacio específico

### parking.vehicle
- `get_current_vehicles_summary()`: Resumen de vehículos activos

## Tecnologías

- **Backend**: Python/Odoo ORM
- **Frontend**: Odoo Web Framework, JavaScript (OWL), CSS3
- **Visualización**: Grid CSS para layout 2D

## 👤 Autor

**Sago20**
- GitHub: [@sago20](https://github.com/sago20)
- Email: sago20@gmail.com

## 📝 Licencia

Este proyecto está bajo la Licencia LGPL-3.

## 🤝 Contribuir

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📞 Soporte

Si encuentras algún bug o tienes sugerencias, abre un [Issue](https://github.com/sago20/smart-parking/issues).

---

Hecho con ❤️ para la comunidad de Odoo
