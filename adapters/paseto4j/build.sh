. ../_shared/java/build.sh
javac -d "$OUT/classes" -cp "$OUT/classes:$OUT/lib/*" Main.java
echo 2026.2 > "$OUT/VERSION"
