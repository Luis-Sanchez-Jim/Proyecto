<?php

namespace App\Http\Requests;

use Illuminate\Contracts\Validation\ValidationRule;
use Illuminate\Foundation\Http\FormRequest;

class StoreEmployeRequest extends FormRequest
{
    public function authorize(): bool { return true; }

    public function rules(): array
    {
        return [
            'name'     => 'required|string|max:255',
            'document' => 'required|string|max:50|unique:employes,document',
            'role'     => 'required|string|max:100',
            'age'      => 'required|integer|min:18|max:100',
        ];
    }
}
