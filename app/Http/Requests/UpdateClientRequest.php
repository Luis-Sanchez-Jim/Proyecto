<?php

namespace App\Http\Requests;

use Illuminate\Contracts\Validation\ValidationRule;
use Illuminate\Foundation\Http\FormRequest;

class UpdateClientRequest extends FormRequest
{
    public function authorize(): bool { return true; }

    public function rules(): array
    {
        return [
            'name'     => 'sometimes|string|max:255',
            'document' => ['sometimes', 'string', 'max:50', Rule::unique('clients', 'document')->ignore($this->client)],
            'age'      => 'sometimes|integer|min:1|max:120',
        ];
    }
}