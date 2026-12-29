<?php
// phpMyAdmin settings from environment variables (names follow the upstream container image). Any variable can also
// be read from a file: set NAME_FILE.
declare(strict_types=1);
$oc_env = static function (string $name, ?string $default = null): ?string {
    $file = getenv($name . '_FILE');
    if ($file !== false && $file !== '') { return rtrim((string) file_get_contents($file), "\r\n"); }
    $v = getenv($name);
    return ($v === false || $v === '') ? $default : $v;
};

// Cookie encryption secret: set PMA_BLOWFISH_SECRET (32 bytes or more) when running more than one replica; otherwise
// the entrypoint makes one per container.
$cfg['blowfish_secret'] = $oc_env('PMA_BLOWFISH_SECRET')
    ?? (is_readable('/tmp/phpmyadmin/blowfish_secret') ? (string) file_get_contents('/tmp/phpmyadmin/blowfish_secret') : '');
if (strlen($cfg['blowfish_secret']) > 32 && ctype_xdigit($cfg['blowfish_secret'])) {
    $cfg['blowfish_secret'] = hex2bin(substr($cfg['blowfish_secret'], 0, 64));
}

// Servers: PMA_HOSTS (comma-separated) or PMA_HOST, with PMA_PORT(S) and optional PMA_VERBOSE(S) labels.
$hosts = array_filter(array_map('trim', explode(',', $oc_env('PMA_HOSTS', $oc_env('PMA_HOST', 'db')))));
$ports = array_map('trim', explode(',', $oc_env('PMA_PORTS', $oc_env('PMA_PORT', '3306'))));
$labels = array_map('trim', explode(',', $oc_env('PMA_VERBOSES', $oc_env('PMA_VERBOSE', ''))));
$i = 0;
foreach ($hosts as $n => $host) {
    $i++;
    $cfg['Servers'][$i]['host'] = $host;
    $cfg['Servers'][$i]['port'] = $ports[$n] ?? $ports[0];
    $cfg['Servers'][$i]['verbose'] = $labels[$n] ?? '';
    $cfg['Servers'][$i]['auth_type'] = 'cookie';
    $cfg['Servers'][$i]['compress'] = false;
    $cfg['Servers'][$i]['AllowNoPassword'] = false;
    if ($user = $oc_env('PMA_CONTROLUSER')) {
        $cfg['Servers'][$i]['controluser'] = $user;
        $cfg['Servers'][$i]['controlpass'] = $oc_env('PMA_CONTROLPASS', '');
        $cfg['Servers'][$i]['pmadb'] = $oc_env('PMA_PMADB', 'phpmyadmin');
    }
}
// PMA_ARBITRARY=1 lets users type any server name on the login page.
$cfg['AllowArbitraryServer'] = filter_var($oc_env('PMA_ARBITRARY', '0'), FILTER_VALIDATE_BOOLEAN);
if ($uri = $oc_env('PMA_ABSOLUTE_URI')) { $cfg['PmaAbsoluteUri'] = $uri; }

$cfg['TempDir'] = '/tmp/phpmyadmin';
$cfg['UploadDir'] = '';
$cfg['SaveDir'] = '';
$cfg['VersionCheck'] = false;          // new versions come with new images
$cfg['ShowPhpInfo'] = false;
$cfg['LoginCookieValidity'] = (int) $oc_env('PMA_LOGIN_COOKIE_VALIDITY', '1440');
$cfg['MaxRows'] = 50;
if (is_readable('/etc/phpmyadmin/config.user.inc.php')) { include '/etc/phpmyadmin/config.user.inc.php'; }
