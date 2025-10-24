# Control de Versiones - Smart Parking

Este módulo utiliza Git para el control de versiones. Aquí encontrarás comandos útiles para trabajar con diferentes versiones.

## 📌 Versión Actual Guardada

**v1.0-funcional** - Versión inicial completamente funcional del dashboard
- 60 espacios de parqueo (3 pisos × 20 espacios)
- Visualización 2D con colores
- Auto-refresh cada 30 segundos
- Simulación de sensores desde menú
- Tabla de vehículos activos

---

## 🔄 Comandos Útiles

### Ver el historial de versiones
```bash
cd /odoo-gas/odoo-one/addons/smart_parking
git log --oneline --decorate --graph
```

### Ver todas las versiones guardadas (tags)
```bash
cd /odoo-gas/odoo-one/addons/smart_parking
git tag -l -n1
```

### Ver qué archivos han cambiado
```bash
cd /odoo-gas/odoo-one/addons/smart_parking
git status
```

### Ver diferencias con la versión guardada
```bash
cd /odoo-gas/odoo-one/addons/smart_parking
git diff
```

---

## 💾 Guardar una Nueva Versión

### 1. Guardar cambios actuales
```bash
cd /odoo-gas/odoo-one/addons/smart_parking
git add .
git commit -m "Descripción de los cambios realizados"
```

### 2. Crear una etiqueta para marcar una versión importante
```bash
git tag -a v1.1-nombre-caracteristica -m "Descripción de la versión"
```

---

## ⏮️ Restaurar una Versión Anterior

### Opción 1: Ver una versión anterior SIN modificar archivos
```bash
cd /odoo-gas/odoo-one/addons/smart_parking
git show v1.0-funcional
```

### Opción 2: Restaurar TODOS los archivos a la v1.0-funcional
**⚠️ CUIDADO: Esto descartará TODOS los cambios no guardados**
```bash
cd /odoo-gas/odoo-one/addons/smart_parking
git checkout v1.0-funcional
```

### Opción 3: Restaurar UN SOLO archivo a la v1.0-funcional
```bash
cd /odoo-gas/odoo-one/addons/smart_parking
git checkout v1.0-funcional -- ruta/al/archivo.py
```

### Opción 4: Crear una rama desde la v1.0-funcional
```bash
cd /odoo-gas/odoo-one/addons/smart_parking
git checkout -b nueva-funcionalidad v1.0-funcional
```

---

## 🔀 Trabajar con Ramas (Recomendado para experimentar)

### Crear una rama para experimentar sin afectar la versión funcional
```bash
cd /odoo-gas/odoo-one/addons/smart_parking
git checkout -b experimental
# ... hacer cambios y probar ...
git add .
git commit -m "Cambios experimentales"
```

### Volver a la rama principal (master)
```bash
git checkout master
```

### Ver todas las ramas
```bash
git branch -a
```

### Fusionar cambios de una rama experimental a master (si funcionó)
```bash
git checkout master
git merge experimental
```

---

## 📦 Crear un Backup Completo (Archivo ZIP)

```bash
cd /odoo-gas/odoo-one/addons
tar -czf smart_parking_backup_$(date +%Y%m%d_%H%M%S).tar.gz smart_parking/
```

---

## 🚀 Flujo de Trabajo Recomendado

1. **Trabajar en una rama experimental:**
   ```bash
   git checkout -b feature-nueva-funcionalidad
   ```

2. **Hacer cambios y guardarlos:**
   ```bash
   git add .
   git commit -m "Descripción de los cambios"
   ```

3. **Probar en Odoo:**
   - Reiniciar contenedor: `docker restart odoo-one_odoo17_1`
   - Actualizar módulo en Odoo

4. **Si funciona, fusionar con master:**
   ```bash
   git checkout master
   git merge feature-nueva-funcionalidad
   git tag -a v1.1 -m "Nueva funcionalidad agregada"
   ```

5. **Si NO funciona, volver a la versión funcional:**
   ```bash
   git checkout master
   git branch -D feature-nueva-funcionalidad
   ```

---

## 📝 Notas Importantes

- Siempre haz `git status` antes de cambiar de versión
- Los commits no afectan la base de datos, solo los archivos de código
- Después de restaurar una versión, debes reiniciar Odoo y actualizar el módulo
- Usa ramas para experimentar sin riesgo
- Los tags (v1.0-funcional, etc.) marcan versiones importantes y estables

---

## 🆘 Recuperación de Emergencia

Si algo sale mal y necesitas volver a la versión funcional:

```bash
cd /odoo-gas/odoo-one/addons/smart_parking
git reset --hard v1.0-funcional
docker restart odoo-one_odoo17_1
# Luego actualiza el módulo en Odoo
```

**⚠️ ADVERTENCIA:** `git reset --hard` descartará TODOS los cambios no guardados.
