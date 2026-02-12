<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Translation extends Model
{
    protected $fillable = [
        'source_lang',
        'target_lang',
        'source_text',
        'translated_text',
        'provider',
        'status',
        'meta',
    ];

    protected $casts = [
        'meta' => 'array',
    ];
}
