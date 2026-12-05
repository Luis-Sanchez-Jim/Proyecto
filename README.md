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
- **Local:** `http://127.0.0`
- **Producción:** `https://ygtnw.website`
- **Documentación interactiva (Scramble):** `/docs/api` *(acceso restringido exclusivamente a usuarios autenticados con rol `admin`)*.

### Autenticación (Laravel Sanctum)
La API utiliza tokens **Bearer** con expiración de 7 días.
1. Envía una petición `POST` a `/api/v1/login` con el encabezado `Accept: application/json` y el cuerpo JSON:
   ```json
   {
     "email": "email@ejemplo.com",
     "password": "tu-password"
   }
   ```
2. Copia el `token` recibido y envíalo en el encabezado de las demás peticiones:
   ```text
   Authorization: Bearer <TU_TOKEN>
   ```

### Autorización y Roles (Policies)
- **Rol `admin`:** Acceso completo (CRUD) sobre `clients`, `employes` y `reports`, además de acceso a la documentación en `/docs/api`.
- **Rol `user`:** Puede crear nuevos reportes (`POST /api/v1/reports`) y consultar únicamente sus propios reportes (`GET /api/v1/reports`). El acceso a `clients`, `employes` y operaciones de modificación/eliminación está restringido (`403 Forbidden`).

### Endpoints Principales (`/api/v1`)

| Método | Ruta | Descripción | Permisos |
| :--- | :--- | :--- | :--- |
| `POST` | `/login` | Inicia sesión y devuelve el Bearer Token | Público |
| `POST` | `/logout` | Revoca el token actual | Autenticado |
| `GET` | `/clients` | Lista todos los clientes | Solo `admin` |
| `POST` | `/clients` | Registra un nuevo cliente | Solo `admin` |
| `GET` | `/clients/{id}` | Muestra el detalle de un cliente | Solo `admin` |
| `PUT/PATCH` | `/clients/{id}` | Actualiza los datos de un cliente | Solo `admin` |
| `DELETE` | `/clients/{id}` | Elimina un cliente | Solo `admin` |
| `GET` | `/employes` | Lista todos los empleados | Solo `admin` |
| `POST` | `/employes` | Registra un nuevo empleado | Solo `admin` |
| `GET` | `/employes/{id}` | Muestra el detalle de un empleado | Solo `admin` |
| `PUT/PATCH` | `/employes/{id}` | Actualiza los datos de un empleado | Solo `admin` |
| `DELETE` | `/employes/{id}` | Elimina un empleado | Solo `admin` |
| `GET` | `/reports` | Lista todos los reportes (`admin`) o los propios (`user`) | `admin` / `user` |
| `POST` | `/reports` | Crea un nuevo reporte o novedad | `admin` / `user` |
| `GET` | `/reports/{id}` | Muestra el detalle de un reporte | `admin` / dueño |
| `PUT/PATCH` | `/reports/{id}` | Actualiza un reporte | Solo `admin` |
| `DELETE` | `/reports/{id}` | Elimina un reporte | Solo `admin` |


