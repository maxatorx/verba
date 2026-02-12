<?php

namespace Tests\Feature;

use Illuminate\Support\Facades\Http;
use Tests\TestCase;

class TranslateApiTest extends TestCase
{
    public function test_it_translates_text(): void
    {
        Http::fake([
            'translate.googleapis.com/*' => Http::response([
                [['Hello', 'Bonjour', null, null, 1]],
                null,
                'fr',
            ], 200),
        ]);

        $response = $this->postJson('/api/v1/translate', [
            'q' => 'Bonjour',
            'source' => 'fr',
            'target' => 'en',
        ]);

        $response->assertStatus(200)->assertJsonPath('translatedText', 'Hello');
    }

    public function test_it_validates_payload(): void
    {
        $response = $this->postJson('/api/v1/translate', [
            'q' => '',
            'source' => 'fr',
            'target' => 'fr',
        ]);

        $response->assertStatus(422)->assertJsonStructure([
            'error' => ['message', 'details'],
        ]);
    }
}
