<?php
// WordPress settings from environment variables. Any variable can also be read from a file: set NAME_FILE.
function oc_env(string $name, ?string $default = null): ?string {
    $file = getenv($name . '_FILE');
    if ($file !== false && $file !== '') { return rtrim((string) file_get_contents($file), "\r\n"); }
    $v = getenv($name);
    return ($v === false || $v === '') ? $default : $v;
}

define('DB_NAME',     oc_env('WORDPRESS_DB_NAME', 'wordpress'));
define('DB_USER',     oc_env('WORDPRESS_DB_USER', 'wordpress'));
define('DB_PASSWORD', oc_env('WORDPRESS_DB_PASSWORD', ''));
define('DB_HOST',     oc_env('WORDPRESS_DB_HOST', 'mysql'));
define('DB_CHARSET',  'utf8mb4');
define('DB_COLLATE',  '');
$table_prefix = oc_env('WORDPRESS_TABLE_PREFIX', 'wp_');

// Keys and salts: from variables, or generated once and kept in the data volume.
$keys = ['AUTH_KEY', 'SECURE_AUTH_KEY', 'LOGGED_IN_KEY', 'NONCE_KEY', 'AUTH_SALT', 'SECURE_AUTH_SALT', 'LOGGED_IN_SALT', 'NONCE_SALT'];
$stored = is_readable('/var/wordpress/keys.php') ? (include '/var/wordpress/keys.php') : [];
foreach ($keys as $k) {
    define($k, oc_env('WORDPRESS_' . $k, $stored[$k] ?? ''));
}

// Site address. Behind the OpenShift Route TLS ends at the router; nginx passes the browser's scheme.
if ($url = oc_env('WORDPRESS_URL')) {
    define('WP_HOME', rtrim($url, '/'));
    define('WP_SITEURL', rtrim($url, '/'));
}
if (($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '') === 'https') { $_SERVER['HTTPS'] = 'on'; }

// wp-content (themes, plugins, uploads) is in the data volume; the core is read-only and updated by new images.
define('WP_CONTENT_DIR', '/var/wordpress/wp-content');
if (defined('WP_HOME')) { define('WP_CONTENT_URL', WP_HOME . '/wp-content'); }
define('WP_AUTO_UPDATE_CORE', false);
define('FS_METHOD', 'direct');
define('WP_DEBUG', filter_var(oc_env('WORDPRESS_DEBUG', 'false'), FILTER_VALIDATE_BOOLEAN));
define('WP_DEBUG_LOG', '/dev/stderr');
define('DISABLE_WP_CRON', filter_var(oc_env('WORDPRESS_DISABLE_WP_CRON', 'false'), FILTER_VALIDATE_BOOLEAN));
if ($extra = oc_env('WORDPRESS_CONFIG_EXTRA')) { eval($extra); }

if (!defined('ABSPATH')) { define('ABSPATH', __DIR__ . '/'); }
require_once ABSPATH . 'wp-settings.php';
