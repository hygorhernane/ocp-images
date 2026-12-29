<?php
// Container paths, loaded by Matomo's own bootstrap.php hook (web, tracker and console). The code is read-only:
// config.ini.php and tmp/ live in the data volume.
define('PIWIK_USER_PATH', getenv('MATOMO_DATA_DIR') ?: '/var/matomo');
