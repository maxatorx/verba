<?php

namespace App\Services;

use Illuminate\Support\Facades\Http;

class TranslateService
{
    public function translate(string $text, string $source, string $target): string
    {
        $endpoint = config('services.translate.endpoint');
        if (!$endpoint) {
            throw new \RuntimeException('Translation provider not configured.');
        }

        $timeout = (int) config('services.translate.timeout', 8);
        $client = (string) config('services.translate.client', 'gtx');

        $response = Http::timeout($timeout)->get($endpoint, [
            'client' => $client,
            'sl' => $source,
            'tl' => $target,
            'dt' => 't',
            'q' => $text,
        ]);

        if (!$response->ok()) {
            throw new \RuntimeException('Translation provider unavailable.');
        }

        $data = $response->json();
        if (!is_array($data) || !isset($data[0]) || !is_array($data[0])) {
            throw new \RuntimeException('Translation unavailable.');
        }

        $translated = '';
        foreach ($data[0] as $segment) {
            if (is_array($segment) && isset($segment[0]) && is_string($segment[0])) {
                $translated .= $segment[0];
            }
        }

        $translated = trim($translated);
        if ($translated === '') {
            throw new \RuntimeException('Translation unavailable.');
        }

        return $translated;
    }
}
