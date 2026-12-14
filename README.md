# NEXUS POS

Sistema web de punto de venta para un comercio pequeño, desarrollado con Django y PostgreSQL.

## Funciones incluidas

- Inicio de sesión y cierre de sesión.
- Panel con resumen de ventas y alertas de inventario.
- Categorías y productos: alta, consulta, edición y eliminación.
- Búsqueda de productos por nombre, SKU o código de barras.
- Registro de entradas de inventario y bitácora de movimientos.
- Punto de venta con carrito, control de existencias, cobro en efectivo y cambio.
- Historial y detalle de ventas.
- Apertura y cierre de caja con cálculo de diferencia.
- Reportes básicos de ventas y cierres.

## Requisitos

- Python 3.12 o superior compatible con tu instalación de Django.
- PostgreSQL 18.
- PowerShell en Windows.

## Instalación en Windows

1. Descomprime el proyecto en tu carpeta de trabajo.
2. Conserva tu entorno virtual `venv` si ya lo tienes. Si no, crea uno:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
3. Instala dependencias:
   ```powershell
   python -m pip install -r requirements.txt
   ```
4. Crea un archivo `.env` en la raíz copiando `.env.example` y coloca la contraseña de tu usuario PostgreSQL.
5. Asegúrate de que exista la base `nexus_pos` y que `nexus_user` tenga permisos sobre ella.
6. Genera las migraciones y crea las tablas:
   ```powershell
   python manage.py makemigrations inventario ventas caja
   python manage.py migrate
   ```
7. Crea el usuario administrador:
   ```powershell
   python manage.py createsuperuser
   ```
8. Inicia el servidor:
   ```powershell
   python manage.py runserver
   ```
9. Abre http://127.0.0.1:8000/

## Primer uso recomendado

1. Inicia sesión con el superusuario.
2. Entra a Categorías y crea al menos una categoría.
3. En Inventario, registra productos.
4. Abre Caja e ingresa el fondo inicial.
5. En Punto de venta, agrega productos y realiza una venta de prueba.
6. Revisa el historial, el detalle de venta y los reportes.

## Consideraciones

- La aplicación está pensada para desarrollo local y demostración de portafolio; no está lista para exponerse públicamente en producción.
- Antes de publicar, configura una clave secreta privada, `DEBUG=False`, hosts permitidos, HTTPS, respaldos y controles de acceso.
- La caja implementa una sesión abierta global para una terminal; no incluye múltiples sucursales ni terminales.
- Los cobros son únicamente en efectivo. No incluye CFDI ni integración bancaria.
- Los recursos de Bootstrap se cargan desde CDN, por lo que la interfaz requiere conexión a internet para esos estilos.
