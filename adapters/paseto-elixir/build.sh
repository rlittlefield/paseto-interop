export MIX_ENV=prod MIX_DEPS_PATH="$OUT/deps" MIX_BUILD_PATH="$OUT/build"
mix local.hex --force > /dev/null
mix local.rebar --force > /dev/null
mix deps.get --check-locked > /dev/null
mix compile
echo 1.5.0 > "$OUT/VERSION"
