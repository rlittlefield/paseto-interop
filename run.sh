#!/bin/bash
# Runs the whole suite in a VMPal VM, and writes results/ and the table in README.md.
# None of the libraries run on this Mac.
#
#   ./run.sh                     everything
#   ./run.sh --only pyseto,pvx   only these adapters, with results in results/partial/
#   ./run.sh --fresh             delete the VM first, and start again from nothing
#   ./run.sh --keep-running      leave the VM on afterwards
set -euo pipefail
cd "$(dirname "$0")"

VM=paseto-interop
IMAGE_SYSTEM=download:agentOS   # VMPal's small Linux: no access to this Mac or its network
HOME_IN_VM=/opt/interop

vmpal() {
  if type -P vmpal > /dev/null; then
    command vmpal "$@"
  else
    /Applications/VMPal.app/Contents/Helpers/VMPalMachine.app/Contents/MacOS/VMPalMachine --cli "$@"
  fi
}
in_vm() { vmpal exec "$VM" --admin --timeout 3h -- bash -c "$1"; }

fresh='' keep='' only=''
while [ $# -gt 0 ]; do
  case "$1" in
    --fresh) fresh=1 ;;
    --keep-running) keep=1 ;;
    --only) only="${2:?--only needs adapter names}"; shift ;;
    *) sed -n '2,8s/^# \{0,1\}//p' "$0"; exit 2 ;;
  esac
  shift
done
[[ "$only" =~ ^[A-Za-z0-9._,-]*$ ]] || { echo "Adapter names can't have those characters" >&2; exit 2; }

if [ -n "$fresh" ] && vmpal info "$VM" > /dev/null 2>&1; then
  vmpal delete "$VM" --force --permanently
fi
if ! vmpal info "$VM" > /dev/null 2>&1; then
  vmpal create "$IMAGE_SYSTEM" --name "$VM" --cpus 6 --memory 8 --disk 64 --wait
fi
if ! vmpal status "$VM" > /dev/null 2>&1; then
  vmpal start "$VM" --background --wait
fi
if [ -z "$keep" ]; then trap 'vmpal stop "$VM" > /dev/null' EXIT; fi

# Send the project over, replacing what was there. Builds are kept elsewhere, in $HOME_IN_VM/build.
bundle=$(mktemp -d)
COPYFILE_DISABLE=1 tar --no-xattrs -czf "$bundle/project.tgz" adapters suite vm
in_vm "mkdir -p $HOME_IN_VM"
vmpal cp --admin "$bundle/project.tgz" "$VM:$HOME_IN_VM/project.tgz"
rm -r "$bundle"
in_vm "cd $HOME_IN_VM && rm -rf project && mkdir project && tar -xzf project.tgz -C project"

if ! in_vm "cmp -s $HOME_IN_VM/project/vm/provision.sh $HOME_IN_VM/provisioned.sh"; then
  echo "Installing the toolchains (several minutes, only when vm/provision.sh changes)"
  in_vm "bash $HOME_IN_VM/project/vm/provision.sh && cp $HOME_IN_VM/project/vm/provision.sh $HOME_IN_VM/provisioned.sh"
fi

status=0 # it fails if an adapter doesn't build, but still has results for the others
in_vm "cd $HOME_IN_VM/project && python3 suite/run.py ${only:+--only $only}" || status=$?

results=results
if [ -n "$only" ]; then results=results/partial; fi
mkdir -p "$results"
for file in report.md results.json; do
  vmpal cp --admin "$VM:$HOME_IN_VM/project/results/$file" "$results/$file"
done
if [ -z "$only" ]; then python3 suite/readme.py; fi
echo
echo "Wrote $results/report.md and $results/results.json"
exit $status
