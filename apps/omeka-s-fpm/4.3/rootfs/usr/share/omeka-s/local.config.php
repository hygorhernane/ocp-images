<?php
// Settings of this image; mount your own file here to change them.
return [
    'logger' => ['log' => true, 'path' => 'php://stderr', 'priority' => \Laminas\Log\Logger::NOTICE],
    'http_client' => ['sslcapath' => null, 'sslcafile' => null],
    'cli' => ['phpcli_path' => '/usr/bin/php'],
    'thumbnails' => ['types' => ['large' => ['constraint' => 800], 'medium' => ['constraint' => 200], 'square' => ['constraint' => 200]],
                     'thumbnailer_options' => ['imagemagick_dir' => null]],
    'translator' => ['locale' => getenv('OMEKA_LOCALE') ?: 'en_US'],
    'service_manager' => ['aliases' => [
        'Omeka\File\Store' => 'Omeka\File\Store\Local',
        'Omeka\File\Thumbnailer' => 'Omeka\File\Thumbnailer\Gd',              // no ImageMagick in the image
        'Omeka\Job\DispatchStrategy' => 'Omeka\Job\DispatchStrategy\Synchronous',   // no shell to start background programs with
    ]],
];
