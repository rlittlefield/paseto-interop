. ../_shared/java/build.sh
mvn -q -B dependency:copy-dependencies -f kotlinc.xml -DoutputDirectory="$OUT/kotlinc"
java -cp "$OUT/kotlinc/*" org.jetbrains.kotlin.cli.jvm.K2JVMCompiler Main.kt \
  -d "$OUT/classes" -no-stdlib -no-reflect -jvm-target 21 -nowarn \
  -cp "$OUT/classes:$(echo "$OUT"/lib/*.jar | tr ' ' ':')"
echo 0.9.0 > "$OUT/VERSION"
