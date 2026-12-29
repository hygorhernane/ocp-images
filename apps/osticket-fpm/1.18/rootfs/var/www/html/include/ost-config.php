<?php
// Settings from the environment. Nothing is written here: the code is read-only.
if (!strcasecmp(basename($_SERVER['SCRIPT_NAME'] ?? ''), basename(__FILE__)) || !defined('INCLUDE_DIR')) { die('kwaheri rafiki!'); }
$oc = static fn(string $k, string $d = ''): string => (($v = getenv($k)) === false || $v === '') ? $d : $v;
define('OSTINSTALLED', TRUE);
define('SECRET_SALT', $oc('OSTICKET_SECRET_SALT'));
define('ADMIN_EMAIL', $oc('OSTICKET_ADMIN_EMAIL'));
define('DBTYPE', 'mysql');
define('DBHOST', $oc('OSTICKET_DB_HOST', 'localhost'));
define('DBNAME', $oc('OSTICKET_DB_NAME', 'osticket'));
define('DBUSER', $oc('OSTICKET_DB_USER', 'osticket'));
define('DBPASS', $oc('OSTICKET_DB_PASSWORD'));
define('TABLE_PREFIX', $oc('OSTICKET_DB_PREFIX', 'ost_'));
if ($oc('OSTICKET_DB_SSL_CA') !== '') { define('DBSSLCA', $oc('OSTICKET_DB_SSL_CA')); }
define('TRUSTED_PROXIES', $oc('OSTICKET_TRUSTED_PROXIES'));
define('LOCAL_NETWORKS', '127.0.0.0/24');
define('SESSION_SESSID', 'OSTSESSID');
