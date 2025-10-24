# 📤 Cómo Subir Smart Parking a GitHub

Guía paso a paso para subir este proyecto a tu cuenta de GitHub (sago20@gmail.com)

---

## 🎯 Opción 1: Crear Repositorio desde GitHub.com (RECOMENDADO)

### Paso 1: Crear el Repositorio en GitHub

1. **Ir a GitHub**: https://github.com
2. **Iniciar sesión** con tu cuenta (sago20@gmail.com)
3. **Click en el botón "+" (arriba derecha)** → "New repository"
4. **Configurar el repositorio:**
   ```
   Repository name: smart-parking
   Description: Sistema inteligente de gestión de estacionamiento para Odoo 17
   Public ✅ (o Private si prefieres)
   ❌ NO marcar "Initialize this repository with a README"
   ❌ NO agregar .gitignore
   ❌ NO agregar license
   ```
5. **Click en "Create repository"**

### Paso 2: Conectar tu Repositorio Local

Después de crear el repositorio, GitHub te mostrará instrucciones. Usa estas:

```bash
cd /odoo-gas/odoo-one/addons/smart_parking

# Agregar el remote de GitHub
git remote add origin https://github.com/sago20/smart-parking.git

# Renombrar la rama principal a 'main' (opcional pero recomendado)
git branch -M main

# Subir el código a GitHub
git push -u origin main
```

**⚠️ IMPORTANTE:** GitHub te pedirá autenticación. Necesitarás usar un **Personal Access Token** en lugar de tu contraseña.

### Paso 3: Crear Personal Access Token

GitHub ya no permite usar contraseñas para push. Necesitas un token:

1. **Ir a:** https://github.com/settings/tokens
2. **Click en "Generate new token" → "Generate new token (classic)"**
3. **Configurar el token:**
   ```
   Note: Odoo Smart Parking
   Expiration: 90 days (o el que prefieras)
   Scopes: Marcar "repo" (seleccionar todos los sub-items)
   ```
4. **Click en "Generate token"**
5. **COPIAR EL TOKEN** (solo se muestra una vez)

### Paso 4: Usar el Token para Subir el Código

Cuando ejecutes `git push`, te pedirá:
```
Username: sago20
Password: [PEGA AQUÍ TU TOKEN, NO TU CONTRASEÑA]
```

---

## 🎯 Opción 2: Usar GitHub CLI (gh)

Si prefieres usar la línea de comandos:

```bash
# Instalar GitHub CLI
curl -fsSL https://cli.github.com/packages/githubcli-archive-keyring.gpg | sudo dd of=/usr/share/keyrings/githubcli-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
sudo apt update
sudo apt install gh

# Autenticarse
gh auth login
# Seleccionar: GitHub.com → HTTPS → Yes → Login with a web browser

# Crear y subir el repositorio
cd /odoo-gas/odoo-one/addons/smart_parking
gh repo create smart-parking --public --source=. --remote=origin --push
```

---

## 🎯 Opción 3: Usar SSH (Más seguro para uso frecuente)

### Paso 1: Generar SSH Key

```bash
# Generar nueva SSH key
ssh-keygen -t ed25519 -C "sago20@gmail.com"
# Presiona Enter para aceptar la ubicación por defecto
# Opcional: Ingresa una contraseña o deja en blanco

# Iniciar el agente SSH
eval "$(ssh-agent -s)"

# Agregar la clave SSH
ssh-add ~/.ssh/id_ed25519

# Copiar la clave pública
cat ~/.ssh/id_ed25519.pub
```

### Paso 2: Agregar SSH Key a GitHub

1. **Ir a:** https://github.com/settings/keys
2. **Click en "New SSH key"**
3. **Configurar:**
   ```
   Title: Odoo Server
   Key: [PEGAR LA CLAVE PÚBLICA que copiaste]
   ```
4. **Click en "Add SSH key"**

### Paso 3: Conectar con SSH

```bash
cd /odoo-gas/odoo-one/addons/smart_parking

# Agregar remote con SSH
git remote add origin git@github.com:sago20/smart-parking.git

# Subir el código
git branch -M main
git push -u origin main
```

---

## 📋 Comandos Preparados (Copiar y Pegar)

Una vez que hayas creado el repositorio en GitHub:

```bash
# Ir al directorio del proyecto
cd /odoo-gas/odoo-one/addons/smart_parking

# Agregar el remote (HTTPS)
git remote add origin https://github.com/sago20/smart-parking.git

# Renombrar rama a main
git branch -M main

# Ver el estado
git status

# Subir todo a GitHub
git push -u origin main

# Subir los tags también
git push --tags
```

---

## ✅ Verificar que Funcionó

Después de hacer push, ve a:
```
https://github.com/sago20/smart-parking
```

Deberías ver:
- ✅ Todos los archivos del proyecto
- ✅ El README.md con badges
- ✅ Los tags (v1.0-funcional)
- ✅ El historial de commits

---

## 🔄 Comandos Futuros para Actualizar GitHub

Cada vez que hagas cambios:

```bash
cd /odoo-gas/odoo-one/addons/smart_parking

# Ver cambios
git status

# Agregar cambios
git add .

# Hacer commit
git commit -m "Descripción de los cambios"

# Subir a GitHub
git push

# Si creaste un nuevo tag
git push --tags
```

---

## 🆘 Solución de Problemas

### Error: "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/sago20/smart-parking.git
```

### Error: "Authentication failed"
- Asegúrate de usar el **Personal Access Token**, no tu contraseña
- Verifica que el token tenga permisos de "repo"

### Error: "Permission denied (publickey)"
- Verifica que hayas agregado tu SSH key a GitHub
- Prueba la conexión: `ssh -T git@github.com`

### Guardar credenciales para no escribir token cada vez
```bash
git config --global credential.helper store
```

**⚠️ Advertencia:** Esto guarda el token en texto plano en tu disco.

---

## 📚 Recursos Adicionales

- [Documentación GitHub - Crear Repositorio](https://docs.github.com/es/get-started/quickstart/create-a-repo)
- [Documentación GitHub - SSH Keys](https://docs.github.com/es/authentication/connecting-to-github-with-ssh)
- [Documentación GitHub - Personal Access Tokens](https://docs.github.com/es/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token)

---

## 🎉 Después de Subir a GitHub

Tu repositorio estará disponible en:
```
https://github.com/sago20/smart-parking
```

Podrás:
- ✅ Compartir el código con otros
- ✅ Trabajar desde diferentes computadoras
- ✅ Colaborar con otros desarrolladores
- ✅ Tener backup automático en la nube
- ✅ Usar GitHub Actions para CI/CD
- ✅ Documentar issues y features
