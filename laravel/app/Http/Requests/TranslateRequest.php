<?php

namespace App\Http\Requests;

use Illuminate\Foundation\Http\FormRequest;
use Illuminate\Contracts\Validation\Validator;
use Illuminate\Http\Exceptions\HttpResponseException;

class TranslateRequest extends FormRequest
{
    public function authorize(): bool
    {
        return true;
    }

    protected function prepareForValidation(): void
    {
        if ($this->has('q') && !$this->has('text')) {
            $this->merge(['text' => $this->input('q')]);
        }
    }

    public function rules(): array
    {
        return [
            'text' => ['required', 'string', 'min:1', 'max:5000'],
            'source' => ['required', 'string', 'alpha', 'size:2'],
            'target' => ['required', 'string', 'alpha', 'size:2'],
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
