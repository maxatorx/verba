<?php

namespace App\Http\Requests;

use Illuminate\Foundation\Http\FormRequest;
use Illuminate\Contracts\Validation\Validator;
use Illuminate\Http\Exceptions\HttpResponseException;

class StoreTranslationRequest extends FormRequest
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
        if ($this->has('source') && !$this->has('source_lang')) {
            $this->merge(['source_lang' => $this->input('source')]);
        }
        if ($this->has('target') && !$this->has('target_lang')) {
            $this->merge(['target_lang' => $this->input('target')]);
        }
    }

    public function rules(): array
    {
        return [
            'text' => ['required', 'string', 'min:1', 'max:5000'],
            'source_lang' => ['required', 'string', 'min:2', 'max:10', 'regex:/^[A-Za-z-]+$/'],
            'target_lang' => ['required', 'string', 'min:2', 'max:10', 'regex:/^[A-Za-z-]+$/', 'different:source_lang'],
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
