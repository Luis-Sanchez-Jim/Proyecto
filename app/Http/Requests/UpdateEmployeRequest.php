<?php

namespace App\Http\Requests;

use Illuminate\Contracts\Validation\ValidationRule;
use Illuminate\Foundation\Http\FormRequest;

class UpdateEmployeRequest extends FormRequest
{
    public function authorize(): bool { return true; }

    public function rules(): array
    {
        return [
            'name'     => 'sometimes|string|max:255',
            'document' => ['sometimes', 'string', 'max:50', Rule::unique('employes', 'document')->ignore($this->employe)],
            'role'     => 'sometimes|string|max:100',
            'age'      => 'sometimes|integer|min:18|max:100',
        ];
    }
}
