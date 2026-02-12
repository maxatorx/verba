<?php

namespace App\Services;

use App\Models\Translation;
use Illuminate\Pagination\LengthAwarePaginator;

class TranslationService
{
    public function create(array $payload): Translation
    {
        return Translation::create([
            'source_lang' => $payload['source_lang'],
            'target_lang' => $payload['target_lang'],
            'source_text' => $payload['text'],
            'translated_text' => null,
            'status' => 'pending',
        ]);
    }

    public function get(int $id): ?Translation
    {
        return Translation::find($id);
    }

    public function update(Translation $translation, array $payload): Translation
    {
        $translation->fill([
            'translated_text' => $payload['translated_text'] ?? $translation->translated_text,
            'status' => $payload['status'] ?? $translation->status,
            'provider' => $payload['provider'] ?? $translation->provider,
            'meta' => array_key_exists('meta', $payload) ? $payload['meta'] : $translation->meta,
        ]);

        $translation->save();

        return $translation;
    }

    public function list(int $perPage): LengthAwarePaginator
    {
        return Translation::query()
            ->orderByDesc('id')
            ->paginate($perPage);
    }
}
