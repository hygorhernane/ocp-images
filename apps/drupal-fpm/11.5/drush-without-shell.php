<?php
// Build step. Drush runs updates, translations and module installs in a second Drush process, which it starts through a
// shell even for the site it already works on. The final image has no shell: start that process directly.
$t = file_get_contents($argv[1]);
$old = "        \$cmd = \$this->getCommandLine();\n        parent::start(\$callback, \$env);";
$new = "        if (\$this->siteAlias->isLocal()) { \$this->overrideCommandLine(array_values(array_map('strval', \$this->processArgs()))); }\n" . $old;
if (substr_count($t, $old) !== 1) { fwrite(STDERR, "SiteProcess::start() changed: look at this patch again\n"); exit(1); }
file_put_contents($argv[1], str_replace($old, $new, $t));
