<?php

use Illuminate\Support\Facades\Route;
use App\Http\Controllers\Api\V1\AuthController;
use App\Http\Controllers\Api\V1\ClientController;
use App\Http\Controllers\Api\V1\EmployeController;
use App\Http\Controllers\Api\V1\ReportController;

Route::prefix('v1')->as('api.v1.')->group(function () {
    Route::post('login', [AuthController::class, 'login']);

    Route::middleware('auth:sanctum')->group(function () {
        Route::post('logout', [AuthController::class, 'logout']);

        Route::apiResource('clients', ClientController::class);
        Route::apiResource('employes', EmployeController::class);
        Route::apiResource('reports', ReportController::class);
    });
});
