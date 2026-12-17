# Sourced by the .NET adapters' build.sh.
export DOTNET_CLI_TELEMETRY_OPTOUT=1 DOTNET_NOLOGO=1
dotnet publish adapter.csproj --artifacts-path "$OUT/artifacts" -o "$OUT/bin" -p:RestoreLockedMode=true -v quiet
