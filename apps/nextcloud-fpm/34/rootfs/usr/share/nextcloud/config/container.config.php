<?php
// Container settings, copied into the config folder at every start (do not edit there; set the variables).
// Nextcloud merges every *.config.php in its config folder with config.php.
$env = static function (string $name, ?string $default = null): ?string {
    $file = getenv($name . '_FILE');
    if ($file !== false && $file !== '' && is_readable($file)) {
        return rtrim(file_get_contents($file), "\r\n");
    }
    $value = getenv($name);
    return ($value === false || $value === '') ? $default : $value;
};

$CONFIG = [
    // Shipped apps are read-only; apps from the app store go to the volume.
    'apps_paths' => [
        ['path' => '/var/www/html/apps', 'url' => '/apps', 'writable' => false],
        ['path' => '/var/nextcloud/apps', 'url' => '/custom_apps', 'writable' => true],
    ],
    'datadirectory' => '/var/nextcloud/data',
    // Logs go to PHP's error log, which php-fpm sends to the container output.
    'log_type' => 'errorlog',
    'loglevel' => (int) $env('NEXTCLOUD_LOG_LEVEL', '2'),
    'memcache.local' => '\OC\Memcache\APCu',
    // Hour (UTC) when heavy daily background jobs may start.
    'maintenance_window_start' => (int) $env('NEXTCLOUD_MAINTENANCE_WINDOW_START', '1'),
    // Updates come as a new image, never from the web interface.
    'upgrade.disable-web' => true,
    'updatechecker' => false,
    'integrity.check.disabled' => false,
    'check_data_directory_permissions' => true,
    'htaccess.RewriteBase' => '/',
    'overwriteprotocol' => $env('NEXTCLOUD_OVERWRITE_PROTOCOL', 'https'),
    'trusted_proxies' => array_filter(explode(' ', $env('NEXTCLOUD_TRUSTED_PROXIES', '10.0.0.0/8 172.16.0.0/12 192.168.0.0/16'))),
    'forwarded_for_headers' => ['HTTP_X_FORWARDED_FOR'],
];

if ($env('NEXTCLOUD_TRUSTED_DOMAINS') !== null) {
    $CONFIG['trusted_domains'] = array_values(array_filter(explode(' ', $env('NEXTCLOUD_TRUSTED_DOMAINS'))));
}
if ($env('NEXTCLOUD_URL') !== null) {
    $CONFIG['overwrite.cli.url'] = $env('NEXTCLOUD_URL');
}
if ($env('REDIS_HOST') !== null) {
    $CONFIG['memcache.distributed'] = '\OC\Memcache\Redis';
    $CONFIG['memcache.locking'] = '\OC\Memcache\Redis';
    $CONFIG['redis'] = [
        'host' => $env('REDIS_HOST'),
        'port' => (int) $env('REDIS_PORT', '6379'),
        'password' => $env('REDIS_PASSWORD', ''),
    ];
}
// More settings from a PHP file that returns an array (the Helm chart uses this). They win over the ones above.
$extra = $env('NEXTCLOUD_EXTRA_CONFIG');
if ($extra !== null && is_readable($extra)) {
    $CONFIG = array_replace($CONFIG, (static fn (string $file): array => require $file)($extra));
}
unset($env, $extra);
