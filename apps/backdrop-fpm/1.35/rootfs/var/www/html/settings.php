<?php
// Settings from variables.
$oc = fn (string $k, string $d = '') => ($v = getenv($k)) === false || $v === '' ? $d : $v;
$databases['default']['default'] = [
    'driver' => 'mysql', 'host' => $oc('DB_HOST', 'mariadb'), 'port' => $oc('DB_PORT', '3306'), 'database' => $oc('DB_NAME', 'backdrop'),
    'username' => $oc('DB_USERNAME', 'backdrop'), 'password' => $oc('DB_PASSWORD'), 'prefix' => '', 'charset' => 'utf8mb4', 'collation' => 'utf8mb4_general_ci',
];
$config_directories['active'] = '/var/backdrop/config/active';
$config_directories['staging'] = '/var/backdrop/config/staging';
$settings['hash_salt'] = $oc('HASH_SALT');
if ($settings['hash_salt'] === '') { http_response_code(500); error_log('HASH_SALT is required'); exit('HASH_SALT is required'); }
$settings['update_free_access'] = FALSE;
$settings['restore_free_access'] = FALSE;
$settings['backup_directory'] = '';
$settings['backdrop_drupal_compatibility'] = TRUE;
if ($oc('TRUSTED_HOSTS') !== '') { $settings['trusted_host_patterns'] = array_map(fn ($h) => '^' . preg_quote(trim($h)) . '$', explode(',', $oc('TRUSTED_HOSTS'))); }
// The Route ends TLS and sends the visitor's address along.
if (($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '') === 'https') { $_SERVER['HTTPS'] = 'on'; }
$settings['reverse_proxy'] = TRUE;
$settings['reverse_proxy_addresses'] = [$_SERVER['REMOTE_ADDR'] ?? '127.0.0.1'];
ini_set('session.gc_maxlifetime', 200000);
ini_set('session.cookie_lifetime', 2000000);
$settings['404_fast_paths_exclude'] = '/\/(?:styles)|(?:system\/files)\//';
$settings['404_fast_paths'] = '/\.(?:txt|png|gif|jpe?g|css|js|ico|swf|flv|cgi|bat|pl|dll|exe|asp)$/i';
$settings['404_fast_html'] = '<!DOCTYPE html><html lang="en"><head><title>404 Not Found</title></head><body><h1>Not Found</h1></body></html>';
unset($oc);
