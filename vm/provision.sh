#!/bin/bash
# Installs the language toolchains. Runs as root: inside the VM, once per change to this file, or on GitHub.
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq --no-install-recommends \
  git curl ca-certificates unzip build-essential pkg-config libsodium-dev libssl-dev \
  python3 python3-venv python3-dev \
  golang-go \
  cargo rustc \
  nodejs npm node-gyp \
  php-cli php-gmp php-mbstring php-curl php-xml php-bcmath composer \
  ruby-full bundler \
  cmake libcjson-dev \
  lua5.1 liblua5.1-0-dev luarocks \
  elixir erlang-dev erlang-crypto erlang-public-key erlang-ssl \
  openjdk-25-jdk-headless maven \
  dotnet-sdk-10.0 \
  > /dev/null
