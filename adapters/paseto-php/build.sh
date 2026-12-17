export COMPOSER_ALLOW_SUPERUSER=1
cp composer.json composer.lock "$OUT/"
composer install --working-dir="$OUT" --no-interaction --no-progress --no-scripts --no-plugins
composer show --working-dir="$OUT" --locked --format=json paragonie/paseto | php -r 'echo json_decode(stream_get_contents(STDIN))->versions[0];' > "$OUT/VERSION"
