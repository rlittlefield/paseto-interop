commit=c4472926cca253b381f040e725282a9558c8efa4 # there are no releases
rm -rf "$OUT/source" "$OUT/build"
git init -q "$OUT/source"
git -C "$OUT/source" fetch -q --depth 1 https://github.com/authenticvision/libpaseto $commit
git -C "$OUT/source" checkout -q FETCH_HEAD
cmake -S "$OUT/source" -B "$OUT/build" -DCMAKE_BUILD_TYPE=Release > /dev/null
cmake --build "$OUT/build" --target paseto > /dev/null
cc -O2 -Wall -Werror -I"$OUT/source/include" adapter.c -o "$OUT/adapter" \
  -L"$OUT/build" -Wl,-rpath,"$OUT/build" -lpaseto -lsodium -lcjson
git -C "$OUT/source" rev-parse --short HEAD > "$OUT/VERSION"
