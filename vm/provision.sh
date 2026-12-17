#!/bin/bash
# Installs the language toolchains. Runs as root inside the VM, once per change to this file.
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
  > /dev/null
