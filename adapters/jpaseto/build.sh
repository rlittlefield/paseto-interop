. ../_shared/java/build.sh
javac -d "$OUT/classes" -cp "$OUT/classes:$OUT/lib/*" Main.java
echo 0.7.0 > "$OUT/VERSION"
