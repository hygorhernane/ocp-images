<?php
// Settings come from variables. Constants of a class can only use other constants.
foreach (['BASE_URL' => 'http://localhost', 'APP_LANGUAGE' => 'english', 'DB_HOST' => 'mariadb', 'DB_NAME' => 'easyappointments', 'DB_USERNAME' => 'easyappointments', 'DB_PASSWORD' => ''] as $k => $default) {
    $v = getenv($k);
    define('EA_' . $k, $v === false || $v === '' ? $default : $v);
}
define('EA_DEBUG', getenv('APP_DEBUG') === 'true');

class Config
{
    const BASE_URL = EA_BASE_URL;
    const LANGUAGE = EA_APP_LANGUAGE;
    const DEBUG_MODE = EA_DEBUG;
    const DB_HOST = EA_DB_HOST;
    const DB_NAME = EA_DB_NAME;
    const DB_USERNAME = EA_DB_USERNAME;
    const DB_PASSWORD = EA_DB_PASSWORD;
}
