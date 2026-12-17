import java.security.interfaces.ECPrivateKey;
import java.security.interfaces.ECPublicKey;
import java.security.interfaces.EdECPrivateKey;
import java.security.interfaces.EdECPublicKey;
import java.security.interfaces.RSAPrivateKey;
import java.security.interfaces.RSAPublicKey;
import java.util.Arrays;
import org.bouncycastle.crypto.params.Ed25519PrivateKeyParameters;
import org.bouncycastle.util.BigIntegers;
import org.paseto4j.commons.SecretKey;
import org.paseto4j.version2.PrivateKey;
import org.paseto4j.version2.PublicKey;

public class Main {
  public static void main(String[] args) throws Exception {
    Harness.serve(
        job ->
            switch (job.op) {
              case "encode" -> Harness.token(encode(job));
              case "decode" -> Harness.payload(decode(job));
              case "paserk-encode" -> Harness.paserk(writePaserk(job));
              case "paserk-decode" -> Harness.key(readPaserk(job));
              default -> throw new Harness.Unsupported(job);
            });
  }

  // Each version has its own classes, with the same names.

  static String encode(Harness.Job job) throws Exception {
    String payload = job.payload, footer = job.footer, implicit = job.implicit;
    return switch (job.feature()) {
      case "v1.local" -> org.paseto4j.version1.Paseto.encrypt(local(job), payload, footer);
      case "v1.public" ->
          org.paseto4j.version1.Paseto.sign((RSAPrivateKey) job.privateKey(), payload, footer);
      case "v2.local" -> org.paseto4j.version2.Paseto.encrypt(local(job), payload, footer);
      case "v2.public" ->
          org.paseto4j.version2.Paseto.sign(PrivateKey.fromBytes(job.key()), payload, footer);
      case "v3.local" ->
          org.paseto4j.version3.Paseto.encrypt(local(job), payload, footer, implicit);
      case "v3.public" ->
          org.paseto4j.version3.Paseto.sign(
              (ECPrivateKey) job.privateKey(), payload, footer, implicit);
      case "v4.local" ->
          org.paseto4j.version4.Paseto.encrypt(local(job), payload, footer, implicit);
      case "v4.public" ->
          org.paseto4j.version4.Paseto.sign(
              (EdECPrivateKey) job.privateKey(), payload, footer, implicit);
      default -> throw new Harness.Unsupported(job);
    };
  }

  static String decode(Harness.Job job) throws Exception {
    String token = job.token, footer = job.footer, implicit = job.implicit;
    return switch (job.feature()) {
      case "v1.local" -> org.paseto4j.version1.Paseto.decrypt(local(job), token, footer);
      case "v1.public" ->
          org.paseto4j.version1.Paseto.parse((RSAPublicKey) job.publicKey(), token, footer);
      case "v2.local" -> org.paseto4j.version2.Paseto.decrypt(local(job), token, footer);
      case "v2.public" ->
          org.paseto4j.version2.Paseto.parse(PublicKey.fromBytes(job.key()), token, footer);
      case "v3.local" -> org.paseto4j.version3.Paseto.decrypt(local(job), token, footer, implicit);
      case "v3.public" ->
          org.paseto4j.version3.Paseto.parse(
              (ECPublicKey) job.publicKey(), token, footer, implicit);
      case "v4.local" -> org.paseto4j.version4.Paseto.decrypt(local(job), token, footer, implicit);
      case "v4.public" ->
          org.paseto4j.version4.Paseto.parse(
              (EdECPublicKey) job.publicKey(), token, footer, implicit);
      default -> throw new Harness.Unsupported(job);
    };
  }

  static SecretKey local(Harness.Job job) {
    return SecretKey.fromBytes(job.key());
  }

  static String writePaserk(Harness.Job job) throws Exception {
    return switch (job.feature()) {
      case "v3.local" -> org.paseto4j.paserk.version3.Paserk.encodeLocal(local(job));
      case "v3.lid" -> org.paseto4j.paserk.version3.Paserk.localId(local(job));
      case "v3.secret" ->
          org.paseto4j.paserk.version3.Paserk.encodeSecretKey((ECPrivateKey) job.privateKey());
      case "v3.sid" ->
          org.paseto4j.paserk.version3.Paserk.secretKeyId((ECPrivateKey) job.privateKey());
      case "v3.public" ->
          org.paseto4j.paserk.version3.Paserk.encodePublicKey((ECPublicKey) job.publicKey());
      case "v3.pid" ->
          org.paseto4j.paserk.version3.Paserk.publicKeyId((ECPublicKey) job.publicKey());
      case "v4.local" -> org.paseto4j.paserk.version4.Paserk.encodeLocal(local(job));
      case "v4.lid" -> org.paseto4j.paserk.version4.Paserk.localId(local(job));
      case "v4.secret" ->
          org.paseto4j.paserk.version4.Paserk.encodeSecretKey((EdECPrivateKey) job.privateKey());
      case "v4.sid" ->
          org.paseto4j.paserk.version4.Paserk.secretKeyId((EdECPrivateKey) job.privateKey());
      case "v4.public" ->
          org.paseto4j.paserk.version4.Paserk.encodePublicKey((EdECPublicKey) job.publicKey());
      case "v4.pid" ->
          org.paseto4j.paserk.version4.Paserk.publicKeyId((EdECPublicKey) job.publicKey());
      default -> throw new Harness.Unsupported(job);
    };
  }

  /** It gives the JDK's key types, so this gets the raw keys out of them. */
  static byte[] readPaserk(Harness.Job job) throws Exception {
    return switch (job.feature()) {
      case "v3.local" -> org.paseto4j.paserk.version3.Paserk.decodeLocal(job.paserk).toBytes();
      case "v3.secret" ->
          BigIntegers.asUnsignedByteArray(
              48, org.paseto4j.paserk.version3.Paserk.decodeSecretKey(job.paserk).getS());
      case "v3.public" ->
          Harness.compress(org.paseto4j.paserk.version3.Paserk.decodePublicKey(job.paserk));
      case "v4.local" -> org.paseto4j.paserk.version4.Paserk.decodeLocal(job.paserk).toBytes();
      case "v4.secret" -> {
        byte[] seed =
            org.paseto4j.paserk.version4.Paserk.decodeSecretKey(job.paserk).getBytes().get();
        byte[] pair = Arrays.copyOf(seed, 64);
        new Ed25519PrivateKeyParameters(seed, 0).generatePublicKey().encode(pair, 32);
        yield pair;
      }
      case "v4.public" -> {
        byte[] encoded =
            org.paseto4j.paserk.version4.Paserk.decodePublicKey(job.paserk).getEncoded();
        yield Arrays.copyOfRange(encoded, encoded.length - 32, encoded.length);
      }
      default -> throw new Harness.Unsupported(job);
    };
  }
}
