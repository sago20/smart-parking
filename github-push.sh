#!/bin/bash
# Script para configurar y subir Smart Parking a GitHub

REPO_DIR="/odoo-gas/odoo-one/addons/smart_parking"
GITHUB_USER="sago20"
REPO_NAME="smart-parking"

cd "$REPO_DIR" || exit 1

echo ""
echo "═══════════════════════════════════════════════════════════"
echo "       🅿️  Smart Parking - Setup GitHub"
echo "═══════════════════════════════════════════════════════════"
echo ""
echo "📧 Usuario: $GITHUB_USER"
echo "📦 Repositorio: $REPO_NAME"
echo ""

# Verificar si ya existe el remote
if git remote | grep -q "origin"; then
    echo "⚠️  El remote 'origin' ya existe:"
    git remote -v | grep origin
    echo ""
    read -p "¿Deseas eliminarlo y reconfigurar? (s/N): " reconfig

    if [[ "$reconfig" == "s" || "$reconfig" == "S" ]]; then
        git remote remove origin
        echo "✅ Remote eliminado"
    else
        echo "❌ Operación cancelada"
        exit 0
    fi
fi

echo ""
echo "Selecciona el método de conexión:"
echo "1) HTTPS (requiere Personal Access Token)"
echo "2) SSH (requiere SSH key configurada)"
echo ""
read -p "Opción [1-2]: " method

case $method in
    1)
        echo ""
        echo "📝 Configurando HTTPS..."
        REMOTE_URL="https://github.com/$GITHUB_USER/$REPO_NAME.git"
        git remote add origin "$REMOTE_URL"
        echo "✅ Remote agregado: $REMOTE_URL"
        echo ""
        echo "⚠️  IMPORTANTE:"
        echo "   - Cuando hagas 'git push', te pedirá:"
        echo "     Username: $GITHUB_USER"
        echo "     Password: [TU PERSONAL ACCESS TOKEN]"
        echo ""
        echo "   - NO uses tu contraseña de GitHub"
        echo "   - Crea un token en: https://github.com/settings/tokens"
        echo ""
        ;;
    2)
        echo ""
        echo "🔐 Configurando SSH..."
        REMOTE_URL="git@github.com:$GITHUB_USER/$REPO_NAME.git"
        git remote add origin "$REMOTE_URL"
        echo "✅ Remote agregado: $REMOTE_URL"
        echo ""
        echo "⚠️  IMPORTANTE:"
        echo "   - Asegúrate de haber agregado tu SSH key a GitHub"
        echo "   - Verifica con: ssh -T git@github.com"
        echo ""
        ;;
    *)
        echo "❌ Opción inválida"
        exit 1
        ;;
esac

echo ""
read -p "¿Deseas cambiar la rama de 'master' a 'main'? (s/N): " rename_branch

if [[ "$rename_branch" == "s" || "$rename_branch" == "S" ]]; then
    git branch -M main
    BRANCH="main"
    echo "✅ Rama renombrada a 'main'"
else
    BRANCH="master"
    echo "ℹ️  Manteniendo rama 'master'"
fi

echo ""
echo "📊 Estado actual:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
git log --oneline --decorate -5
echo ""
git remote -v
echo ""

echo ""
read -p "¿Deseas hacer PUSH ahora a GitHub? (s/N): " do_push

if [[ "$do_push" == "s" || "$do_push" == "S" ]]; then
    echo ""
    echo "🚀 Subiendo a GitHub..."
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

    if git push -u origin "$BRANCH"; then
        echo ""
        echo "✅ Código subido exitosamente!"

        echo ""
        read -p "¿Deseas subir los tags también? (s/N): " push_tags

        if [[ "$push_tags" == "s" || "$push_tags" == "S" ]]; then
            git push --tags
            echo "✅ Tags subidos"
        fi

        echo ""
        echo "═══════════════════════════════════════════════════════════"
        echo "       ✅ ¡TODO LISTO!"
        echo "═══════════════════════════════════════════════════════════"
        echo ""
        echo "🌐 Tu repositorio está en:"
        echo "   https://github.com/$GITHUB_USER/$REPO_NAME"
        echo ""
        echo "📝 Para futuras actualizaciones, usa:"
        echo "   git add ."
        echo "   git commit -m 'mensaje'"
        echo "   git push"
        echo ""
    else
        echo ""
        echo "❌ Error al subir a GitHub"
        echo ""
        echo "Posibles soluciones:"
        echo "1. Verifica que el repositorio exista en GitHub:"
        echo "   https://github.com/$GITHUB_USER/$REPO_NAME"
        echo ""
        echo "2. Si usas HTTPS, verifica tu Personal Access Token"
        echo "   https://github.com/settings/tokens"
        echo ""
        echo "3. Si usas SSH, verifica tu conexión:"
        echo "   ssh -T git@github.com"
        echo ""
        echo "4. Lee la guía completa:"
        echo "   cat GITHUB_SETUP.md"
        echo ""
    fi
else
    echo ""
    echo "ℹ️  Configuración completa. Para subir más tarde ejecuta:"
    echo "   git push -u origin $BRANCH"
    echo ""
fi
