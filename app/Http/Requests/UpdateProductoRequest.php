<?php

namespace App\Http\Requests;

use Illuminate\Foundation\Http\FormRequest;
use Illuminate\Validation\Rule;

class UpdateProductoRequest extends FormRequest
{
    public function authorize(): bool
    {
        return true;
    }

    public function rules(): array
    {
        return [
            'nombre'       => 'sometimes|string|max:255',
            'referencia'   => ['sometimes', 'string', Rule::unique('productos', 'referencia')->ignore($this->producto)],
            'marca'        => 'sometimes|string|max:255',
            'precio'       => 'sometimes|numeric|min:0',
            'stock'        => 'sometimes|integer|min:0',
            'proveedor_id' => 'sometimes|exists:proveedores,id',
        ];
    }
}
