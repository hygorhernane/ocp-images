<?php
// Roundcube settings from environment variables (names follow the upstream container image). Any variable can also
// be read from a file: set NAME_FILE. More settings: mount /etc/roundcube/config.local.inc.php.
$oc_env = static function (string $name, ?string $default = null): ?string {
    $file = getenv($name . '_FILE');
    if ($file !== false && $file !== '') { return rtrim((string) file_get_contents($file), "\r\n"); }
    $v = getenv($name);
    return ($v === false || $v === '') ? $default : $v;
};
$config = [];

// Database: pgsql, mysql, or sqlite (a file in /var/roundcube, one replica only).
$type = $oc_env('ROUNDCUBEMAIL_DB_TYPE', 'pgsql');
if ($type === 'sqlite') {
    $config['db_dsnw'] = 'sqlite:////var/roundcube/db/sqlite.db?mode=0646';
} else {
    $config['db_dsnw'] = sprintf('%s://%s:%s@%s%s/%s', $type,
        rawurlencode($oc_env('ROUNDCUBEMAIL_DB_USER', 'roundcube')), rawurlencode($oc_env('ROUNDCUBEMAIL_DB_PASSWORD', '')),
        $oc_env('ROUNDCUBEMAIL_DB_HOST', $type === 'mysql' ? 'mysql' : 'postgresql'),
        ($p = $oc_env('ROUNDCUBEMAIL_DB_PORT')) ? ":$p" : '', $oc_env('ROUNDCUBEMAIL_DB_NAME', 'roundcube'));
}

// Mail servers: ssl://host:993 or tls://host:143 for IMAP; tls://host:587 for SMTP.
$config['imap_host'] = $oc_env('ROUNDCUBEMAIL_DEFAULT_HOST', 'tls://imap:143');
$config['smtp_host'] = $oc_env('ROUNDCUBEMAIL_SMTP_SERVER', 'tls://smtp:587');
$config['smtp_user'] = '%u';
$config['smtp_pass'] = '%p';
if ($oc_env('ROUNDCUBEMAIL_SMTP_AUTH', 'true') === 'false') { $config['smtp_user'] = ''; $config['smtp_pass'] = ''; }
if (filter_var($oc_env('ROUNDCUBEMAIL_SKIP_TLS_VERIFY', 'false'), FILTER_VALIDATE_BOOLEAN)) {
    $nv = ['ssl' => ['verify_peer' => false, 'verify_peer_name' => false]];
    $config['imap_conn_options'] = $nv; $config['smtp_conn_options'] = $nv;
}

// Session encryption key (24 characters): set it, the same on every replica.
$config['des_key'] = $oc_env('ROUNDCUBEMAIL_DES_KEY')
    ?? (is_readable('/var/roundcube/des_key') ? trim((string) file_get_contents('/var/roundcube/des_key')) : '');
$config['product_name'] = $oc_env('ROUNDCUBEMAIL_PRODUCT_NAME', 'Roundcube Webmail');
$config['plugins'] = array_values(array_filter(array_map('trim', explode(',', $oc_env('ROUNDCUBEMAIL_PLUGINS', 'archive,zipdownload')))));
$config['skin'] = $oc_env('ROUNDCUBEMAIL_SKIN', 'elastic');
$config['language'] = $oc_env('ROUNDCUBEMAIL_LANGUAGE', 'en_US');
$config['max_message_size'] = $oc_env('ROUNDCUBEMAIL_UPLOAD_MAX_FILESIZE', '25M');

// Container paths: logs to the container log, temporary files in /tmp, the installer off.
$config['log_driver'] = 'php';   // PHP's error log, which goes to the container log
$config['temp_dir'] = '/tmp/roundcube';
$config['enable_installer'] = false;
$config['use_https'] = $oc_env('ROUNDCUBEMAIL_USE_HTTPS', 'false') === 'true';
$config['proxy_whitelist'] = array_filter(explode(',', $oc_env('ROUNDCUBEMAIL_TRUSTED_PROXIES', '')));
if (is_readable('/etc/roundcube/config.local.inc.php')) { include '/etc/roundcube/config.local.inc.php'; }
