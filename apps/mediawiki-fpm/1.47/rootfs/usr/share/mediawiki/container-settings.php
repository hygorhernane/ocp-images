<?php
// Container settings, included at the end of LocalSettings.php by mediawiki-install.
// The code is read-only: uploads and caches go to the data volume, temporary files to /tmp.
$wgUploadDirectory = '/var/mediawiki/images';
$wgCacheDirectory  = '/var/mediawiki/cache';
$wgTmpDirectory    = '/tmp';
// Uploads on unless MEDIAWIKI_ENABLE_UPLOADS=false (the command-line installer always writes them off).
$wgEnableUploads = filter_var( getenv( 'MEDIAWIKI_ENABLE_UPLOADS' ) ?: 'true', FILTER_VALIDATE_BOOLEAN );
// Short page addresses (/wiki/Page_name), matching the nginx site.
$wgArticlePath = '/wiki/$1';
// No shell or ImageMagick in the image: thumbnails use PHP's GD; external tools stay off.
$wgUseImageMagick  = false;
$wgShellRestrictionMethod = false;
// Behind the OpenShift router: trust private addresses for X-Forwarded-For, and redirect to the address in
// $wgServer (set by the installer from --server).
$wgUsePrivateIPs = true;
$wgCdnServersNoPurge = [ '10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16', '127.0.0.1' ];
if ( is_readable( '/var/mediawiki/settings.local.php' ) ) { require '/var/mediawiki/settings.local.php'; }
