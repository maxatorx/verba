<?php

namespace App\Http\Controllers\Api\V1;

use App\Http\Controllers\Controller;
use App\Http\Requests\TranslateRequest;
use App\Services\TranslateService;
use Illuminate\Http\JsonResponse;

class TranslateController extends Controller
{
    public function __construct(private readonly TranslateService $translateService)
    {
    }

    public function __invoke(TranslateRequest $request): JsonResponse
    {
        $payload = $request->validated();

        try {
            $translatedText = $this->translateService->translate(
                $payload['text'],
                $payload['source'],
                $payload['target']
            );
        } catch (\RuntimeException $exception) {
            return response()->json([
                'error' => [
                    'message' => $exception->getMessage(),
                ],
            ], 502);
        }

        return response()->json([
            'translatedText' => $translatedText,
        ]);
    }
}
