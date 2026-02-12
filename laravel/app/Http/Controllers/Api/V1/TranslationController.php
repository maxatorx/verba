<?php

namespace App\Http\Controllers\Api\V1;

use App\Http\Controllers\Controller;
use App\Http\Requests\StoreTranslationRequest;
use App\Http\Requests\UpdateTranslationRequest;
use App\Services\TranslationService;
use Illuminate\Http\JsonResponse;
use App\Models\Translation;

class TranslationController extends Controller
{
    public function __construct(private readonly TranslationService $translationService)
    {
    }

    public function index(): JsonResponse
    {
        $perPage = (int) request()->query('per_page', 20);
        if ($perPage < 1) {
            $perPage = 1;
        }
        if ($perPage > 100) {
            $perPage = 100;
        }

        $paginator = $this->translationService->list($perPage);

        return response()->json([
            'data' => $paginator->getCollection()->map(fn (Translation $translation) => $this->toPayload($translation)),
            'meta' => [
                'current_page' => $paginator->currentPage(),
                'per_page' => $paginator->perPage(),
                'total' => $paginator->total(),
            ],
        ]);
    }

    public function store(StoreTranslationRequest $request): JsonResponse
    {
        $translation = $this->translationService->create($request->validated());

        return response()->json([
            'data' => $this->toPayload($translation),
        ], 201);
    }

    public function show(int $id): JsonResponse
    {
        $translation = $this->translationService->get($id);

        if (!$translation) {
            return response()->json([
                'error' => [
                    'message' => 'Translation not found.',
                ],
            ], 404);
        }

        return response()->json([
            'data' => $this->toPayload($translation),
        ]);
    }

    public function update(UpdateTranslationRequest $request, int $id): JsonResponse
    {
        $translation = $this->translationService->get($id);

        if (!$translation) {
            return response()->json([
                'error' => [
                    'message' => 'Translation not found.',
                ],
            ], 404);
        }

        $updated = $this->translationService->update($translation, $request->validated());

        return response()->json([
            'data' => $this->toPayload($updated),
        ]);
    }

    private function toPayload(Translation $translation): array
    {
        return [
            'id' => $translation->id,
            'source_lang' => $translation->source_lang,
            'target_lang' => $translation->target_lang,
            'source_text' => $translation->source_text,
            'translated_text' => $translation->translated_text,
            'provider' => $translation->provider,
            'status' => $translation->status,
            'created_at' => $translation->created_at?->toISOString(),
            'updated_at' => $translation->updated_at?->toISOString(),
        ];
    }
}
