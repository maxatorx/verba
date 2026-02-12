<?php

use Illuminate\Support\Facades\Route;
use App\Http\Controllers\Api\V1\TranslateController;
use App\Http\Controllers\Api\V1\TranslationController;

Route::prefix('v1')->group(function () {
    Route::post('/translate', TranslateController::class);
    Route::apiResource('translations', TranslationController::class)->only(['index', 'store', 'show', 'update']);
});
