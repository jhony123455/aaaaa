# Cafetería Backend API

Backend desarrollado en Django REST Framework para una aplicación de cafetería con sistema de lealtad, gestión de productos, órdenes y autenticación de usuarios.

## Características

- **Gestión de Productos**: CRUD completo de productos y categorías
- **Sistema de Órdenes**: Creación y seguimiento de órdenes para usuarios autenticados e invitados
- **Sistema de Lealtad**: Puntos de recompensa, canje de premios e historial
- **Autenticación**: Registro, login y gestión de perfiles de usuario
- **API REST**: Endpoints completamente documentados con paginación
- **CORS**: Configurado para permitir conexiones desde frontend

## Tecnologías

- Django 5.2.6
- Django REST Framework 3.16.1
- SQLite (base de datos)
- Token Authentication
- CORS Headers

## Instalación

1. Instalar dependencias:
```bash
pip install django djangorestframework django-cors-headers python-decouple
```

2. Aplicar migraciones:
```bash
python manage.py migrate
```

3. Cargar datos de ejemplo:
```bash
python manage.py load_sample_data
```

4. Crear superusuario (opcional):
```bash
python manage.py createsuperuser
```

5. Ejecutar servidor:
```bash
python manage.py runserver 0.0.0.0:8000
```

## Estructura del Proyecto

```
cafeteria_backend/
├── cafeteria_backend/          # Configuración principal
├── products/                   # App de productos y categorías
├── orders/                     # App de órdenes
├── loyalty/                    # App de sistema de lealtad
├── authentication/             # App de autenticación
└── db.sqlite3                 # Base de datos
```

## API Endpoints

### Autenticación (`/api/auth/`)

- `POST /api/auth/register/` - Registrar nuevo usuario
- `POST /api/auth/login/` - Iniciar sesión
- `POST /api/auth/logout/` - Cerrar sesión (requiere autenticación)
- `GET /api/auth/profile/` - Obtener perfil (requiere autenticación)
- `PUT /api/auth/profile/update/` - Actualizar perfil (requiere autenticación)

### Productos (`/api/products/`)

- `GET /api/products/` - Listar productos (con filtro por categoría)
- `GET /api/products/{id}/` - Detalle de producto
- `GET /api/products/categories/` - Listar categorías
- `GET /api/products/categories/list/` - Lista simple de categorías
- `GET /api/products/{id}/reviews/` - Reviews de un producto
- `POST /api/products/{id}/reviews/add/` - Agregar review (requiere autenticación)

### Órdenes (`/api/orders/`)

- `GET /api/orders/` - Listar órdenes del usuario (requiere autenticación)
- `POST /api/orders/` - Crear nueva orden (requiere autenticación)
- `GET /api/orders/{id}/` - Detalle de orden (requiere autenticación)
- `POST /api/orders/guest/` - Crear orden como invitado
- `PATCH /api/orders/{id}/status/` - Actualizar estado (solo staff)

### Sistema de Lealtad (`/api/loyalty/`)

- `GET /api/loyalty/rewards/` - Listar recompensas disponibles
- `GET /api/loyalty/profile/` - Perfil de lealtad (requiere autenticación)
- `GET /api/loyalty/user-rewards/` - Recompensas del usuario (requiere autenticación)
- `POST /api/loyalty/rewards/redeem/` - Canjear recompensa (requiere autenticación)
- `POST /api/loyalty/user-rewards/{id}/use/` - Usar recompensa (requiere autenticación)
- `GET /api/loyalty/points-history/` - Historial de puntos (requiere autenticación)

## Modelos de Datos

### Usuario (User)
- Utiliza el modelo User de Django
- Campos adicionales en UserProfile: loyalty_points, member_since

### Producto (Product)
- name, description, price, image, category, rating, is_available
- Relación con Category y Review

### Categoría (Category)
- name, description

### Orden (Order)
- user, total, status, customer_info, estimated_time, notes
- Estados: pending, confirmed, preparing, ready, completed, cancelled

### Item de Orden (OrderItem)
- order, product, quantity, price

### Recompensa (Reward)
- name, description, points_cost, image, is_active

### Recompensa de Usuario (UserReward)
- user, reward, redeemed_at, used, used_at

### Historial de Puntos (PointsHistory)
- user, points, description, transaction_type, created_at

## Datos de Ejemplo

El comando `load_sample_data` carga:

- 4 categorías: Café, Bebidas Frías, Panadería, Comida
- 8 productos con precios y ratings
- 4 recompensas del sistema de lealtad
- Usuario demo: `demo@cafe.com` / `123456`

## Autenticación

El sistema utiliza Token Authentication. Para acceder a endpoints protegidos:

1. Hacer login para obtener token
2. Incluir header: `Authorization: Token {token}`

Ejemplo:
```bash
# Login
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email": "demo@cafe.com", "password": "123456"}'

# Usar token
curl -H "Authorization: Token 715d0db4e919cf0a96ffb7f55604f106085e8645" \
  http://localhost:8000/api/loyalty/profile/
```

## CORS

El backend está configurado para permitir todas las conexiones CORS, facilitando la integración con cualquier frontend.

## Administración

Accede al panel de administración en `/admin/` con las credenciales del superusuario para gestionar todos los datos.

## Desarrollo

Para desarrollo local, el servidor debe ejecutarse en `0.0.0.0:8000` para permitir conexiones externas.

## Producción

Para producción, considera:
- Cambiar a una base de datos más robusta (PostgreSQL, MySQL)
- Configurar variables de entorno para settings sensibles
- Usar un servidor WSGI como Gunicorn
- Configurar CORS específicamente para tu dominio
- Habilitar HTTPS

