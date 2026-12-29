<?php
// Settings from the environment. Nothing is written here: the code is read-only.
$oc = static fn(string $k, string $d = ''): string => (($v = getenv($k)) === false || $v === '') ? $d : $v;
$dolibarr_main_url_root = rtrim($oc('DOLI_URL_ROOT', 'http://localhost:8080'), '/');
$dolibarr_main_document_root = '/var/www/html';
$dolibarr_main_url_root_alt = '/custom';
$dolibarr_main_document_root_alt = '/var/www/html/custom';
$dolibarr_main_data_root = '/var/dolibarr/documents';
$dolibarr_main_db_type = $oc('DOLI_DB_TYPE', 'mysqli');
$dolibarr_main_db_host = $oc('DOLI_DB_HOST', 'localhost');
$dolibarr_main_db_port = $oc('DOLI_DB_HOST_PORT', $dolibarr_main_db_type === 'pgsql' ? '5432' : '3306');
$dolibarr_main_db_name = $oc('DOLI_DB_NAME', 'dolibarr');
$dolibarr_main_db_user = $oc('DOLI_DB_USER', 'dolibarr');
$dolibarr_main_db_pass = $oc('DOLI_DB_PASSWORD');
$dolibarr_main_db_prefix = $oc('DOLI_DB_PREFIX', 'llx_');
$dolibarr_main_db_character_set = 'utf8';
$dolibarr_main_db_collation = 'utf8_unicode_ci';
$dolibarr_main_instance_unique_id = $oc('DOLI_INSTANCE_UNIQUE_ID');
$dolibarr_main_authentication = $oc('DOLI_AUTH', 'dolibarr');
$dolibarr_main_auth_ldap_host = $oc('DOLI_LDAP_HOST');
$dolibarr_main_auth_ldap_port = $oc('DOLI_LDAP_PORT', '389');
$dolibarr_main_auth_ldap_version = '3';
$dolibarr_main_auth_ldap_servertype = $oc('DOLI_LDAP_SERVERTYPE', 'openldap');
$dolibarr_main_auth_ldap_login_attribute = $oc('DOLI_LDAP_LOGIN_ATTRIBUTE', 'uid');
$dolibarr_main_auth_ldap_dn = $oc('DOLI_LDAP_DN');
$dolibarr_main_auth_ldap_filter = $oc('DOLI_LDAP_FILTER');
$dolibarr_main_auth_ldap_admin_login = $oc('DOLI_LDAP_BIND_DN');
$dolibarr_main_auth_ldap_admin_pass = $oc('DOLI_LDAP_BIND_PASS');
$dolibarr_main_prod = $oc('DOLI_PROD', '1');
$dolibarr_main_force_https = '0';   // TLS ends at the Route
$dolibarr_nocsrfcheck = '0';
$dolibarr_cron_allow_cli = '1';
$dolibarr_main_restrict_os_commands = 'none';   // no database or archive programs in the image
