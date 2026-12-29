<?php
// Container paths, loaded by Joomla's own defines.php hook (site, administrator, API and CLI). The code is read-only:
// configuration.php lives in the data volume. The installer is kept outside the web root (/usr/share/joomla), so the
// site never redirects to it.
\defined('_JEXEC') or die;
\define('JPATH_CONFIGURATION', getenv('JOOMLA_DATA_DIR') ?: '/var/joomla');
