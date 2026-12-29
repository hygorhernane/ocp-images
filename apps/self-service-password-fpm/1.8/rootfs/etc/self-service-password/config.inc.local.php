<?php
// Settings from variables. For all others see conf/config.inc.php: mount your own file over this one.
$e = fn (string $k, string $d = '') => ($v = getenv($k)) === false || $v === '' ? $d : $v;
define('SMARTY', '/var/www/html/smarty/libs/Smarty.class.php');
$smarty_compile_dir = '/tmp/ssp/templates_c/';
$smarty_cache_dir = '/tmp/ssp/cache/';
$cache_directory = '/tmp/ssp/tokens';
$ldap_url = $e('LDAP_URL', 'ldap://localhost');
$ldap_binddn = $e('LDAP_BINDDN');
$ldap_bindpw = $e('LDAP_BINDPW');
$ldap_base = $e('LDAP_BASE', 'dc=example,dc=com');
$ldap_type = $e('LDAP_TYPE', 'openldap');
$ldap_login_attribute = $e('LDAP_LOGIN_ATTRIBUTE', 'uid');
$ldap_filter = '(&(objectClass=person)(' . $ldap_login_attribute . '={login}))';
if ($ldap_type === 'openldap') { $ldap_use_exop_passwd = true; }   // the server makes the hash and checks its own rules
$keyphrase = $e('KEYPHRASE');
if ($keyphrase === '' || $keyphrase === 'secret') { http_response_code(500); error_log('KEYPHRASE is required'); exit('KEYPHRASE is required'); }
$lang = $e('SSP_LANG', 'en');
$pwd_min_length = (int) $e('PWD_MIN_LENGTH', '12');
$pwd_show_policy = 'always';
$use_questions = false;
$use_sms = false;
$use_tokens = $e('MAIL_SMTP_HOST') !== '';
$reset_url = $e('RESET_URL');
$mail_from = $e('MAIL_FROM', 'noreply@example.com');
$mail_smtp_host = $e('MAIL_SMTP_HOST');
$mail_smtp_port = (int) $e('MAIL_SMTP_PORT', '25');
$mail_smtp_secure = $e('MAIL_SMTP_SECURE');
