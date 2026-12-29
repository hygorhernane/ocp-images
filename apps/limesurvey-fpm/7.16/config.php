<?php
// LimeSurvey configuration read from environment variables (set by the Helm chart).
// A variable NAME_FILE, when set, is read from that file instead (for mounted Secrets).
if (!defined('BASEPATH')) { exit('No direct script access allowed'); }

$env = static function (string $name, ?string $default = null): ?string {
    $file = getenv($name . '_FILE');
    if ($file !== false && $file !== '' && is_readable($file)) {
        return rtrim(file_get_contents($file), "\r\n");
    }
    $value = getenv($name);
    return ($value === false || $value === '') ? $default : $value;
};

$type = $env('LIMESURVEY_DATABASE_TYPE', 'mysql');   // mysql | pgsql
$host = $env('LIMESURVEY_DATABASE_HOST', 'mariadb');
$port = $env('LIMESURVEY_DATABASE_PORT', $type === 'pgsql' ? '5432' : '3306');
$name = $env('LIMESURVEY_DATABASE_NAME', 'limesurvey');

return [
    'components' => [
        'db' => [
            'connectionString' => "$type:host=$host;port=$port;dbname=$name;",
            'emulatePrepare' => true,
            'username' => $env('LIMESURVEY_DATABASE_USER', 'limesurvey'),
            'password' => $env('LIMESURVEY_DATABASE_PASSWORD', ''),
            'charset' => $type === 'pgsql' ? 'utf8' : 'utf8mb4',
            'tablePrefix' => $env('LIMESURVEY_DATABASE_PREFIX', 'lime_'),
        ],
        'urlManager' => [
            'urlFormat' => 'path',
            'rules' => [],
            'showScriptName' => false,   // the web server sends all requests to index.php
        ],
        'session' => [
            'cookieParams' => ['secure' => true, 'httponly' => true, 'samesite' => 'Lax'],
        ],
        'request' => [
            'csrfCookie' => ['secure' => true, 'httpOnly' => true, 'sameSite' => 'Lax'],
        ],
    ],
    'config' => [
        'debug' => (int) $env('LIMESURVEY_DEBUG', '0'),
        'debugsql' => 0,
        'updatable' => false,   // updates come as a new image, never from the web interface
        'force_ssl' => $env('LIMESURVEY_FORCE_SSL', 'off'),
        'mysqlEngine' => 'InnoDB',   // LimeSurvey's default is MyISAM: no transactions, no crash safety
        // Where LimeSurvey writes security.php (encryption keys) and allowed_hosts.php: the data volume.
        // The code folder links both files there, so they are read back from the same place.
        'configdir' => '/var/limesurvey/config',
    ],
];
