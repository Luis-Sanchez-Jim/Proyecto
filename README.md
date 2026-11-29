<p align="center"><a href="https://laravel.com" target="_blank"><img src="https://raw.githubusercontent.com/laravel/art/master/logo-lockup/5%20SVG/2%20CMYK/1%20Full%20Color/laravel-logolockup-cmyk-red.svg" width="400" alt="Laravel Logo"></a></p>

<p align="center">
<a href="https://github.com/laravel/framework/actions"><img src="https://github.com/laravel/framework/workflows/tests/badge.svg" alt="Build Status"></a>
<a href="https://packagist.org/packages/laravel/framework"><img src="https://img.shields.io/packagist/dt/laravel/framework" alt="Total Downloads"></a>
<a href="https://packagist.org/packages/laravel/framework"><img src="https://img.shields.io/packagist/v/laravel/framework" alt="Latest Stable Version"></a>
<a href="https://packagist.org/packages/laravel/framework"><img src="https://img.shields.io/packagist/l/laravel/framework" alt="License"></a>
</p>

## About Laravel

Laravel is a web application framework with expressive, elegant syntax. We believe development must be an enjoyable and creative experience to be truly fulfilling. Laravel takes the pain out of development by easing common tasks used in many web projects, such as:

- [Simple, fast routing engine](https://laravel.com/docs/routing).
- [Powerful dependency injection container](https://laravel.com/docs/container).
- Multiple back-ends for [session](https://laravel.com/docs/session) and [cache](https://laravel.com/docs/cache) storage.
- Expressive, intuitive [database ORM](https://laravel.com/docs/eloquent).
- Database agnostic [schema migrations](https://laravel.com/docs/migrations).
- [Robust background job processing](https://laravel.com/docs/queues).
- [Real-time event broadcasting](https://laravel.com/docs/broadcasting).

Laravel is accessible, powerful, and provides tools required for large, robust applications.

## Learning Laravel

Laravel has the most extensive and thorough [documentation](https://laravel.com/docs) and video tutorial library of all modern web application frameworks, making it a breeze to get started with the framework. You can also check out [Laravel Learn](https://laravel.com/learn), where you will be guided through building a modern Laravel application.

If you don't feel like reading, [Laracasts](https://laracasts.com) can help. Laracasts contains thousands of video tutorials on a range of topics including Laravel, modern PHP, unit testing, and JavaScript. Boost your skills by digging into our comprehensive video library.

## Laravel Sponsors

We would like to extend our thanks to the following sponsors for funding Laravel development. If you are interested in becoming a sponsor, please visit the [Laravel Partners program](https://partners.laravel.com).

### Premium Partners

- **[Vehikl](https://vehikl.com)**
- **[Tighten Co.](https://tighten.co)**
- **[Kirschbaum Development Group](https://kirschbaumdevelopment.com)**
- **[64 Robots](https://64robots.com)**
- **[Curotec](https://www.curotec.com/services/technologies/laravel)**
- **[DevSquad](https://devsquad.com/hire-laravel-developers)**
- **[Redberry](https://redberry.international/laravel-development)**
- **[Active Logic](https://activelogic.com)**

## Contributing

Thank you for considering contributing to the Laravel framework! The contribution guide can be found in the [Laravel documentation](https://laravel.com/docs/contributions).

## Code of Conduct

In order to ensure that the Laravel community is welcoming to all, please review and abide by the [Code of Conduct](https://laravel.com/docs/contributions#code-of-conduct).

## Security Vulnerabilities

If you discover a security vulnerability within Laravel, please send an e-mail to Taylor Otwell via [taylor@laravel.com](mailto:taylor@laravel.com). All security vulnerabilities will be promptly addressed.

## License

The Laravel framework is open-sourced software licensed under the [MIT license](https://opensource.org/licenses/MIT).

## API

### URL Base
- **Local:** `tu-url-local`
- **Producción:** `https://ygtnw.website/`
- **Documentación interactiva (Scramble):** `/docs/api` *(acceso restringido exclusivamente a usuarios autenticados con rol `admin`)*.

### Autenticación (Laravel Sanctum)
La API utiliza tokens **Bearer** con expiración de 7 días.
1. Envía una petición `POST` a `/api/v1/login` con el encabezado `Accept: application/json` y el siguiente cuerpo JSON:
   ```json
   {
     "email": "admin@ejemplo.com",
     "password": "tu-password"
   }
   ```
2. Copia el `token` recibido en la respuesta y envíalo en el encabezado de las demás peticiones:
   ```text
   Authorization: Bearer <TU_TOKEN>
   ```

### Autorización y Roles (Policies)
- **Rol `user` (por defecto):** Puede consultar información mediante peticiones `GET`.
- **Rol `admin`:** Puede consultar, crear, actualizar y eliminar registros (`GET`, `POST`, `PUT/PATCH`, `DELETE`), además de visualizar la documentación en `/docs/api`.

### Endpoints Principales (`/api/v1`)

| Método | Ruta | Descripción | Permisos |
| :--- | :--- | :--- | :--- |
| `POST` | `/login` | Inicia sesión y devuelve el Bearer Token | Público |
| `POST` | `/logout` | Revoca el token actual | Autenticado |
| `GET` | `/proveedores` | Lista todos los proveedores | `user` / `admin` |
| `POST` | `/proveedores` | Crea un nuevo proveedor | Solo `admin` |
| `GET` | `/proveedores/{id}` | Muestra un proveedor específico | `user` / `admin` |
| `PUT/PATCH` | `/proveedores/{id}` | Actualiza un proveedor | Solo `admin` |
| `DELETE` | `/proveedores/{id}` | Elimina un proveedor | Solo `admin` |
| `GET` | `/proveedores/{id}/productos` | Consulta los productos de un proveedor | `user` / `admin` |
| `GET` | `/productos` | Lista todos los productos con su proveedor | `user` / `admin` |
| `POST` | `/productos` | Crea un nuevo producto | Solo `admin` |
| `GET` | `/productos/{id}` | Muestra un producto específico | `user` / `admin` |
| `PUT/PATCH` | `/productos/{id}` | Actualiza un producto | Solo `admin` |
| `DELETE` | `/productos/{id}` | Elimina un producto | Solo `admin` |
| `GET` | `/productos/referencia/{ref}` | Busca productos por referencia | `user` / `admin` |
| `GET` | `/productos/bajo-inventario` | Consulta productos con stock bajo (`?limite=5`) | `user` / `admin` |
| `PATCH` | `/productos/{id}/precio-stock` | Actualiza precio y/o existencias | Solo `admin` |
| `GET` | `/tasa-cambio` | Consulta la tasa de cambio hacia COP (`?moneda=USD`) | `user` / `admin` |

### Consumo de API Pública
Se integró el servicio externo **ExchangeRate-API** (`https://er-api.com{moneda}`) en `app/Services/ApiPublicaService.php` mediante el cliente `Http` de Laravel:
- **Encabezados y parámetros:** Envía `Accept: application/json` y `User-Agent`, aceptando el parámetro dinámico `moneda` (por defecto `USD`).
- **Resiliencia y rendimiento:** Configurado con `timeout(15)`, `retry(2, 200)` y almacenamiento en caché durante 60 minutos (`Cache::remember`).
- **Interpretación de respuestas y códigos HTTP:** Extrae únicamente los campos relevantes del JSON (`rates.COP`, `time_last_update_utc`) y maneja de forma controlada respuestas `200 OK`, errores de cliente (`4xx`), errores del servidor (`5xx`) y fallos de conexión (`504`).

