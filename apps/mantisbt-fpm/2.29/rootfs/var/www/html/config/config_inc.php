<?php
// Settings from the environment. More $g_... settings: mount config/config_local.php.
$oc = static fn(string $k, string $d = ''): string => (($v = getenv($k)) === false || $v === '') ? $d : $v;
$g_db_type = $oc('MANTIS_DB_TYPE', 'mysqli');
$g_hostname = $oc('MANTIS_DB_HOST', 'localhost');
$g_database_name = $oc('MANTIS_DB_NAME', 'mantisbt');
$g_db_username = $oc('MANTIS_DB_USER', 'mantisbt');
$g_db_password = $oc('MANTIS_DB_PASSWORD');
$g_crypto_master_salt = $oc('MANTIS_CRYPTO_MASTER_SALT');
if ($oc('MANTIS_PATH') !== '') { $g_path = $oc('MANTIS_PATH'); }
$g_default_timezone = $oc('TZ', 'UTC');
$g_default_language = $oc('MANTIS_LANGUAGE', 'auto');
$g_file_upload_method = DATABASE;
$g_allow_signup = $oc('MANTIS_ALLOW_SIGNUP', 'false') === 'true' ? ON : OFF;
$g_log_destination = '';
if ($oc('MANTIS_SMTP_HOST') !== '') {
    $g_phpMailer_method = PHPMAILER_METHOD_SMTP;
    $g_smtp_host = $oc('MANTIS_SMTP_HOST'); $g_smtp_port = (int) $oc('MANTIS_SMTP_PORT', '25');
    $g_smtp_username = $oc('MANTIS_SMTP_USER'); $g_smtp_password = $oc('MANTIS_SMTP_PASSWORD'); $g_smtp_connection_mode = $oc('MANTIS_SMTP_SECURE');
} else { $g_enable_email_notification = OFF; }
if ($oc('MANTIS_FROM_EMAIL') !== '') { $g_from_email = $g_webmaster_email = $g_return_path_email = $oc('MANTIS_FROM_EMAIL'); }
if (is_file(__DIR__ . '/config_local.php')) { require __DIR__ . '/config_local.php'; }
