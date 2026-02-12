<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration {
    public function up(): void
    {
        Schema::create('translations', function (Blueprint $table): void {
            $table->id();
            $table->string('source_lang', 10);
            $table->string('target_lang', 10);
            $table->text('source_text');
            $table->text('translated_text')->nullable();
            $table->string('provider', 50)->nullable();
            $table->string('status', 20)->default('pending');
            $table->json('meta')->nullable();
            $table->timestamps();

            $table->index(['source_lang', 'target_lang']);
        });
    }

    public function down(): void
    {
        Schema::dropIfExists('translations');
    }
};
