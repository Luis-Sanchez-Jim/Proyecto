<?php

namespace App\Http\Resources;

use Illuminate\Http\Request;
use Illuminate\Http\Resources\Json\JsonResource;

class ProductoResource extends JsonResource
{
    public function toArray(Request $request): array
    {
        return [
            'id'           => $this->id,
            'nombre'       => $this->nombre,
            'referencia'   => $this->referencia,
            'marca'        => $this->marca,
            'precio'       => (float) $this->precio,
            'stock'        => $this->stock,
            'proveedor_id' => $this->proveedor_id,
            'proveedor'    => new ProveedorResource($this->whenLoaded('proveedor')),
        ];
    }
}
