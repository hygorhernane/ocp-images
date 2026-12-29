<?php
// Settings from the environment, refreshed from the image at every start. Your own: typo3conf/system/local.php.
(static function (): void {
    $c = &$GLOBALS['TYPO3_CONF_VARS'];
    $oc = static fn(string $k): ?string => (($v = getenv($k)) === false || $v === '') ? null : $v;
    foreach (['HOST' => 'host', 'DBNAME' => 'dbname', 'USERNAME' => 'user', 'PASSWORD' => 'password', 'PORT' => 'port'] as $var => $key) {
        $v = $oc("TYPO3_DB_$var");
        if ($v !== null && ($key !== 'port' || ctype_digit($v)) && isset($c['DB']['Connections']['Default']['driver'])) { $c['DB']['Connections']['Default'][$key] = $key === 'port' ? (int) $v : $v; }
    }
    if ($oc('TYPO3_TRUSTED_HOSTS') !== null) { $c['SYS']['trustedHostsPattern'] = $oc('TYPO3_TRUSTED_HOSTS'); }
    if ($oc('TYPO3_REVERSE_PROXY_IP') !== null) { $c['SYS']['reverseProxyIP'] = $c['SYS']['reverseProxySSL'] = $oc('TYPO3_REVERSE_PROXY_IP'); $c['SYS']['reverseProxyHeaderMultiValue'] = 'last'; }
    $c['GFX']['processor_enabled'] = false;   // no ImageMagick in the image
    $c['SYS']['fileCreateMask'] = '0664'; $c['SYS']['folderCreateMask'] = '2775';   // any pod user of group 0
    $c['LOG']['writerConfiguration'][\Psr\Log\LogLevel::WARNING][\TYPO3\CMS\Core\Log\Writer\PhpErrorLogWriter::class] = [];
    if (is_file(__DIR__ . '/local.php')) { require __DIR__ . '/local.php'; }
})();
