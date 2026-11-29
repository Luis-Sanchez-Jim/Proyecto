<?php

namespace App\Http\Requests;

use Illuminate\Foundation\Http\FormRequest;

class StoreProveedorRequest extends FormRequest
{
    public function authorize(): bool
    {
        return true;
    }

    public function rules(): array
    {
        return [
            'nombre'    => 'required|string|max:255',
            'telefono'  => 'required|string|max:50',
            'correo'    => 'required|email|unique:proveedores,correo',
            'direccion' => 'required|string|max:255',
        ];
    }
}
