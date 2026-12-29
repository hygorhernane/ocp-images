<?php
// Drupal settings from environment variables. Any variable can also be read from a file: set NAME_FILE.
$oc_env = function (string $name, ?string $default = null): ?string {
  $file = getenv($name . '_FILE');
  if ($file !== FALSE && $file !== '') { return rtrim((string) file_get_contents($file), "\r\n"); }
  $v = getenv($name);
  return ($v === FALSE || $v === '') ? $default : $v;
};

$driver = $oc_env('DRUPAL_DB_DRIVER', 'pgsql');   // pgsql or mysql
$databases['default']['default'] = [
  'driver'   => $driver,
  'database' => $oc_env('DRUPAL_DB_NAME', 'drupal'),
  'username' => $oc_env('DRUPAL_DB_USER', 'drupal'),
  'password' => $oc_env('DRUPAL_DB_PASSWORD', ''),
  'host'     => $oc_env('DRUPAL_DB_HOST', 'postgresql'),
  'port'     => $oc_env('DRUPAL_DB_PORT', $driver === 'mysql' ? '3306' : '5432'),
  'prefix'   => '',
  'namespace' => 'Drupal\\' . $driver . '\\Driver\\Database\\' . $driver,
  'autoload' => 'core/modules/' . $driver . '/src/Driver/Database/' . $driver . '/',
];

// Hash salt: from a variable, or generated once and kept in the data volume.
$settings['hash_salt'] = $oc_env('DRUPAL_HASH_SALT') ?? (is_readable('/var/drupal/hash_salt.txt') ? trim(file_get_contents('/var/drupal/hash_salt.txt')) : '');

$settings['config_sync_directory'] = '/var/drupal/config/sync';
$settings['file_public_path']  = 'sites/default/files';   // a link to /var/drupal/files
$settings['file_private_path'] = '/var/drupal/private';
$settings['file_temp_path']    = '/tmp';
$settings['update_free_access'] = FALSE;
$settings['skip_permissions_hardening'] = TRUE;            // the code is read-only already
$settings['file_scan_ignore_directories'] = ['node_modules', 'bower_components'];
$settings['entity_update_batch_size'] = 50;

// Behind the OpenShift Route: trust the router for the client address and scheme.
$settings['reverse_proxy'] = TRUE;
$settings['reverse_proxy_addresses'] = array_filter(explode(',', $oc_env('DRUPAL_REVERSE_PROXY_ADDRESSES', $_SERVER['REMOTE_ADDR'] ?? '127.0.0.1')));
$settings['reverse_proxy_trusted_headers'] = \Symfony\Component\HttpFoundation\Request::HEADER_X_FORWARDED_FOR
  | \Symfony\Component\HttpFoundation\Request::HEADER_X_FORWARDED_PROTO | \Symfony\Component\HttpFoundation\Request::HEADER_X_FORWARDED_PORT;
if ($hosts = $oc_env('DRUPAL_TRUSTED_HOSTS')) {
  $settings['trusted_host_patterns'] = array_map(fn($h) => '^' . preg_quote(trim($h)) . '$', explode(',', $hosts));
}

// Optional Redis cache needs the contrib redis module; leave it to a site image.
if (file_exists('/var/drupal/settings.local.php')) { include '/var/drupal/settings.local.php'; }
