<?php

namespace App\Http\Requests;

use Illuminate\Foundation\Http\FormRequest;
use Illuminate\Validation\Rule;

class UpdateProveedorRequest extends FormRequest
{
    public function authorize(): bool
    {
        return true;
    }

    public function rules(): array
    {
        return [
            'nombre'    => 'sometimes|string|max:255',
            'telefono'  => 'sometimes|string|max:50',
            'correo'    => ['sometimes', 'email', Rule::unique('proveedores', 'correo')->ignore($this->proveedor)],
            'direccion' => 'sometimes|string|max:255',
        ];
    }
}
