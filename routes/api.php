<?php

use Illuminate\Support\Facades\Route;
use App\Http\Controllers\Api\V1\AuthController;
use App\Http\Controllers\Api\V1\ProveedorController;
use App\Http\Controllers\Api\V1\ProductoController;
use App\Services\ApiPublicaService;
use Illuminate\Http\Request;

Route::prefix('v1')->group(function () {
    Route::post('login', [AuthController::class, 'login']);

    Route::middleware('auth:sanctum')->group(function () {
        Route::post('logout', [AuthController::class, 'logout']);

        Route::apiResource('proveedores', ProveedorController::class)
            ->parameters(['proveedores' => 'proveedor']);
        Route::get('proveedores/{proveedor}/productos', [ProveedorController::class, 'productosPorProveedor']);

        Route::get('productos/referencia/{referencia}', [ProductoController::class, 'buscarPorReferencia']);
        Route::get('productos/bajo-inventario', [ProductoController::class, 'bajoInventario']);
        Route::patch('productos/{producto}/precio-stock', [ProductoController::class, 'actualizarPrecioStock']);
        Route::apiResource('productos', ProductoController::class);
        Route::get('tasa-cambio', function (Request $request, ApiPublicaService $service) {
        $moneda = $request->query('moneda', 'USD');
        return response()->json($service->obtenerTasaCambio($moneda), 200);
        });
    });
});
