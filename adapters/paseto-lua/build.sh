install() { luarocks --lua-version 5.1 --tree "$OUT/rocks" install "$@" > /dev/null; }
rm -rf "$OUT/rocks"
install lua-cjson 2.1.0-1 # the version its README says to use
install paseto 0.4.0-1
echo 0.4.0 > "$OUT/VERSION"
