<?php

namespace App\Http\Requests;

use Illuminate\Foundation\Http\FormRequest;
use Illuminate\Contracts\Validation\Validator;
use Illuminate\Http\Exceptions\HttpResponseException;

class UpdateTranslationRequest extends FormRequest
{
    public function authorize(): bool
    {
        return true;
    }

    public function rules(): array
    {
        return [
            'translated_text' => ['nullable', 'string', 'min:1', 'max:10000'],
            'status' => ['nullable', 'string', 'in:pending,completed,failed'],
            'provider' => ['nullable', 'string', 'max:50'],
            'meta' => ['nullable', 'array'],
        ];
    }

    protected function failedValidation(Validator $validator): void
    {
        throw new HttpResponseException(response()->json([
            'error' => [
                'message' => 'Validation error.',
                'details' => $validator->errors(),
            ],
        ], 422));
    }
}
