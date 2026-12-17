cp Gemfile Gemfile.lock "$OUT/"
export BUNDLE_GEMFILE="$OUT/Gemfile" BUNDLE_PATH="$OUT/gems" BUNDLE_FROZEN=true
bundle config set --local path "$OUT/gems"
bundle install --quiet
bundle exec ruby -e 'puts Gem.loaded_specs.fetch(ARGV[0]).version' ruby-paseto > "$OUT/VERSION"
