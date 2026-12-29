<?php
// Moodle configuration read from environment variables (set by the Helm chart).
// A variable NAME_FILE, when set, is read from that file instead (for mounted Secrets).

unset($CFG);
global $CFG;
$CFG = new stdClass();

$env = static function (string $name, ?string $default = null): ?string {
    $file = getenv($name . '_FILE');
    if ($file !== false && $file !== '' && is_readable($file)) {
        return rtrim(file_get_contents($file), "\r\n");
    }
    $value = getenv($name);
    // Kubernetes service links (a Service named moodle-database sets MOODLE_DATABASE_PORT=tcp://ip:port): ignore them.
    if ($value !== false && str_ends_with($name, '_PORT') && preg_match('#^(tcp|udp|sctp)://#', $value)) {
        $value = false;
    }
    return ($value === false || $value === '') ? $default : $value;
};
$flag = static function (string $name, bool $default) use ($env): bool {
    $value = $env($name);
    return $value === null ? $default : filter_var($value, FILTER_VALIDATE_BOOLEAN);
};

$CFG->dbtype    = $env('MOODLE_DATABASE_TYPE', 'pgsql');   // pgsql | mariadb | mysqli
$CFG->dblibrary = 'native';
$CFG->dbhost    = $env('MOODLE_DATABASE_HOST', 'postgresql');
$CFG->dbname    = $env('MOODLE_DATABASE_NAME', 'moodle');
$CFG->dbuser    = $env('MOODLE_DATABASE_USER', 'moodle');
$CFG->dbpass    = $env('MOODLE_DATABASE_PASSWORD', '');
$CFG->prefix    = $env('MOODLE_DATABASE_PREFIX', 'mdl_');
$CFG->dboptions = [
    'dbpersist' => false,
    'dbport'    => $env('MOODLE_DATABASE_PORT', ''),
    'dbsocket'  => '',
];
if (in_array($CFG->dbtype, ['mysqli', 'mariadb'], true)) {
    $CFG->dboptions['dbcollation'] = $env('MOODLE_DATABASE_COLLATION', 'utf8mb4_unicode_ci');
}

$CFG->wwwroot  = $env('MOODLE_URL', 'http://localhost:8080');
$CFG->dataroot = $env('MOODLE_DATA_DIR', '/var/moodledata');
$CFG->admin    = 'admin';

// Behind an OpenShift Route or Ingress that terminates TLS.
// Off by default: the nginx in front passes the browser's scheme (HTTPS) and port to PHP.
// Set true only when a TLS proxy sits in front of a web server that does not pass them.
$CFG->sslproxy     = $flag('MOODLE_SSL_PROXY', false);
$CFG->reverseproxy = $flag('MOODLE_REVERSE_PROXY', false);

// Moodle 5 routing: the web server sends unknown paths to /r.php (our nginx site config does).
$CFG->routerconfigured = $flag('MOODLE_ROUTER_CONFIGURED', true);

// Local caches stay on the pod; shared files stay in dataroot.
$CFG->localcachedir = $env('MOODLE_LOCAL_CACHE_DIR', '/tmp/moodle-localcache');

// Group-writable files, so any UID in group 0 can manage them (OpenShift).
$CFG->directorypermissions = 02775;
$CFG->filepermissions      = 0664;
$CFG->umaskpermissions     = 0002;

// Optional Redis sessions.
if ($env('MOODLE_REDIS_HOST') !== null) {
    $CFG->session_handler_class   = '\core\session\redis';
    $CFG->session_redis_host      = $env('MOODLE_REDIS_HOST');
    $CFG->session_redis_port      = (int) $env('MOODLE_REDIS_PORT', '6379');
    $CFG->session_redis_auth      = $env('MOODLE_REDIS_PASSWORD', '');
    $CFG->session_redis_prefix    = $env('MOODLE_REDIS_PREFIX', 'moodle_sess_');
    $CFG->session_redis_acquire_lock_timeout = 120;
    $CFG->session_redis_lock_expire = 7200;
}

// Settings an administrator should not change from the web interface in a container.
$CFG->disableupdateautodeploy = true;
$CFG->preventexecpath         = true;

require_once(__DIR__ . '/lib/setup.php');
