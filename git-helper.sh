#!/bin/bash
# Script de ayuda para control de versiones de Smart Parking

REPO_DIR="/odoo-gas/odoo-one/addons/smart_parking"

cd "$REPO_DIR" || exit 1

function show_menu() {
    echo ""
    echo "═══════════════════════════════════════════════════════════"
    echo "       🅿️  Smart Parking - Control de Versiones"
    echo "═══════════════════════════════════════════════════════════"
    echo ""
    echo "1) 📋 Ver versiones guardadas (tags)"
    echo "2) 📊 Ver historial de cambios"
    echo "3) 🔍 Ver archivos modificados"
    echo "4) 💾 Guardar versión actual"
    echo "5) ⏮️  Restaurar versión funcional (v1.0)"
    echo "6) 🔄 Reiniciar Odoo después de cambios"
    echo "7) 📦 Crear backup completo"
    echo "8) ❌ Salir"
    echo ""
    echo "═══════════════════════════════════════════════════════════"
}

function show_tags() {
    echo ""
    echo "📌 Versiones guardadas:"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    git tag -l -n1
    echo ""
    echo "Versión actual: $(git describe --tags 2>/dev/null || echo 'sin tag')"
}

function show_log() {
    echo ""
    echo "📜 Historial de cambios:"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    git log --oneline --decorate --graph --all -10
}

function show_status() {
    echo ""
    echo "📝 Archivos modificados:"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    git status --short
    echo ""
    if [[ -z $(git status --short) ]]; then
        echo "✅ No hay cambios pendientes"
    else
        echo "⚠️  Hay cambios sin guardar"
    fi
}

function save_version() {
    echo ""
    echo "💾 Guardando versión actual..."
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

    # Mostrar cambios
    git status --short

    if [[ -z $(git status --short) ]]; then
        echo "❌ No hay cambios para guardar"
        return
    fi

    echo ""
    read -p "Descripción de los cambios: " desc

    if [[ -z "$desc" ]]; then
        echo "❌ Debes proporcionar una descripción"
        return
    fi

    git add .
    git commit -m "$desc"

    echo ""
    read -p "¿Crear tag para esta versión? (s/N): " create_tag

    if [[ "$create_tag" == "s" || "$create_tag" == "S" ]]; then
        read -p "Nombre del tag (ej: v1.1): " tag_name
        read -p "Descripción del tag: " tag_desc

        if [[ -n "$tag_name" ]]; then
            git tag -a "$tag_name" -m "$tag_desc"
            echo "✅ Tag '$tag_name' creado"
        fi
    fi

    echo "✅ Versión guardada exitosamente"
}

function restore_v1() {
    echo ""
    echo "⏮️  Restaurar versión funcional (v1.0-funcional)"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "⚠️  ADVERTENCIA: Esto descartará TODOS los cambios no guardados"
    echo ""
    git status --short
    echo ""
    read -p "¿Estás seguro? (s/N): " confirm

    if [[ "$confirm" == "s" || "$confirm" == "S" ]]; then
        git reset --hard v1.0-funcional
        echo "✅ Restaurado a v1.0-funcional"
        echo "🔄 No olvides reiniciar Odoo (opción 6)"
    else
        echo "❌ Operación cancelada"
    fi
}

function restart_odoo() {
    echo ""
    echo "🔄 Reiniciando Odoo..."
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    docker restart odoo-one_odoo17_1
    echo "✅ Odoo reiniciado"
    echo "📝 Recuerda actualizar el módulo Smart Parking en Aplicaciones"
}

function create_backup() {
    echo ""
    echo "📦 Creando backup completo..."
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

    TIMESTAMP=$(date +%Y%m%d_%H%M%S)
    BACKUP_FILE="/odoo-gas/odoo-one/addons/smart_parking_backup_${TIMESTAMP}.tar.gz"

    cd /odoo-gas/odoo-one/addons
    tar -czf "$BACKUP_FILE" smart_parking/

    echo "✅ Backup creado: $BACKUP_FILE"
    echo "📊 Tamaño: $(du -h "$BACKUP_FILE" | cut -f1)"
}

# Menú principal
while true; do
    show_menu
    read -p "Selecciona una opción [1-8]: " option

    case $option in
        1) show_tags ;;
        2) show_log ;;
        3) show_status ;;
        4) save_version ;;
        5) restore_v1 ;;
        6) restart_odoo ;;
        7) create_backup ;;
        8) echo "👋 ¡Hasta luego!"; exit 0 ;;
        *) echo "❌ Opción inválida" ;;
    esac

    echo ""
    read -p "Presiona Enter para continuar..."
done
