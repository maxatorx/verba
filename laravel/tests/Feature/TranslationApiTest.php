<?php

namespace Tests\Feature;

use Illuminate\Foundation\Testing\RefreshDatabase;
use Tests\TestCase;

class TranslationApiTest extends TestCase
{
    use RefreshDatabase;

    public function test_it_creates_a_translation(): void
    {
        $payload = [
            'text' => 'Bonjour',
            'source_lang' => 'fr',
            'target_lang' => 'en',
        ];

        $response = $this->postJson('/api/v1/translations', $payload);

        $response
            ->assertStatus(201)
            ->assertJsonPath('data.source_lang', 'fr')
            ->assertJsonPath('data.target_lang', 'en')
            ->assertJsonPath('data.source_text', 'Bonjour')
            ->assertJsonPath('data.status', 'pending');

        $this->assertDatabaseCount('translations', 1);
    }

    public function test_it_validates_payload(): void
    {
        $response = $this->postJson('/api/v1/translations', [
            'text' => '',
            'source_lang' => 'fr',
            'target_lang' => 'fr',
        ]);

        $response->assertStatus(422)->assertJsonStructure([
            'error' => ['message', 'details'],
        ]);
    }

    public function test_it_returns_a_translation(): void
    {
        $create = $this->postJson('/api/v1/translations', [
            'text' => 'Salut',
            'source_lang' => 'fr',
            'target_lang' => 'es',
        ])->assertStatus(201);

        $id = $create->json('data.id');

        $this->getJson("/api/v1/translations/{$id}")
            ->assertStatus(200)
            ->assertJsonPath('data.id', $id)
            ->assertJsonPath('data.source_text', 'Salut');
    }

    public function test_it_updates_a_translation(): void
    {
        $create = $this->postJson('/api/v1/translations', [
            'text' => 'Merci',
            'source_lang' => 'fr',
            'target_lang' => 'en',
        ])->assertStatus(201);

        $id = $create->json('data.id');

        $this->patchJson("/api/v1/translations/{$id}", [
            'translated_text' => 'Thank you',
            'status' => 'completed',
            'provider' => 'manual',
        ])
            ->assertStatus(200)
            ->assertJsonPath('data.translated_text', 'Thank you')
            ->assertJsonPath('data.status', 'completed')
            ->assertJsonPath('data.provider', 'manual');
    }
}
