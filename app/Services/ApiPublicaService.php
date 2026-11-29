<?php

namespace App\Services;

use Illuminate\Http\Client\ConnectionException;
use Illuminate\Support\Facades\Cache;
use Illuminate\Support\Facades\Http;

class ApiPublicaService
{
    public function obtenerTasaCambio(string $monedaBase = 'USD'): array
    {
        $monedaBase = strtoupper($monedaBase);

        return Cache::remember("api_publica_tasa_{$monedaBase}", 3600, function () use ($monedaBase) {
            try {
                $response = Http::withHeaders([
                        'Accept'     => 'application/json',
                        'User-Agent' => 'SecureSys-Laravel/1.0',
                    ])
                    ->withOptions([
                        'force_ip_resolve' => 'v4', // Evita bloqueos por IPv6 en Windows/XAMPP
                    ])
                    ->timeout(15)
                    ->retry(2, 200, throw: false)
                    ->get("https://open.er-api.com/v6/latest/{$monedaBase}");

                if ($response->clientError()) {
                    return [
                        'status_externo' => $response->status(),
                        'disponible'     => false,
                        'mensaje'        => "Parámetro inválido o moneda '{$monedaBase}' no soportada.",
                    ];
                }

                if ($response->serverError()) {
                    return [
                        'status_externo' => $response->status(),
                        'disponible'     => false,
                        'mensaje'        => 'El servicio externo presenta fallas temporales.',
                    ];
                }

                return [
                    'status_externo'       => $response->status(),
                    'disponible'           => true,
                    'moneda_base'          => $monedaBase,
                    'moneda_destino'       => 'COP',
                    'tasa_cop'             => $response->json('rates.COP'),
                    'ultima_actualizacion' => $response->json('time_last_update_utc'),
                ];
            } catch (ConnectionException $e) {
                return [
                    'status_externo' => 504,
                    'disponible'     => false,
                    'mensaje'        => 'Error de conexión con la API pública.',
                    'detalle'        => $e->getMessage(), // Nos dirá la causa exacta de cURL
                ];
            }
        });
    }
}
