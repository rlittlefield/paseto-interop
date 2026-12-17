# Sourced by the Java and Kotlin adapters' build.sh: gets what's in pom.xml, and compiles the harness.
rm -rf "$OUT/lib" "$OUT/classes"
mvn -q -B dependency:copy-dependencies -DoutputDirectory="$OUT/lib" -DincludeScope=runtime
javac -d "$OUT/classes" -cp "$OUT/lib/*" ../_shared/java/Harness.java
