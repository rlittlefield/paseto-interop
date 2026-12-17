import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.PrintStream;
import java.math.BigInteger;
import java.nio.charset.StandardCharsets;
import java.security.KeyFactory;
import java.security.PrivateKey;
import java.security.PublicKey;
import java.security.interfaces.ECPublicKey;
import java.security.spec.PKCS8EncodedKeySpec;
import java.security.spec.X509EncodedKeySpec;
import java.util.HexFormat;
import java.util.LinkedHashMap;
import java.util.Map;
import org.bouncycastle.asn1.ASN1Primitive;
import org.bouncycastle.asn1.DERNull;
import org.bouncycastle.asn1.pkcs.PKCSObjectIdentifiers;
import org.bouncycastle.asn1.pkcs.PrivateKeyInfo;
import org.bouncycastle.asn1.x509.AlgorithmIdentifier;
import org.bouncycastle.jce.ECNamedCurveTable;
import org.bouncycastle.jce.provider.BouncyCastleProvider;
import org.bouncycastle.jce.spec.ECNamedCurveParameterSpec;
import org.bouncycastle.jce.spec.ECPrivateKeySpec;
import org.bouncycastle.jce.spec.ECPublicKeySpec;

/** Answers the jobs in adapters/PROTOCOL.md using an {@link Adapter}. */
public final class Harness {
  public static final ObjectMapper JSON = new ObjectMapper();
  private static final BouncyCastleProvider BOUNCY_CASTLE = new BouncyCastleProvider();

  public interface Adapter {
    Map<String, Object> answer(Job job) throws Exception;
  }

  public static class Unsupported extends RuntimeException {
    public Unsupported(Job job) {
      super("no " + job.op + " for " + job.feature());
    }
  }

  public static final class Job {
    public final String op, version, kind, payload, footer, implicit, token, paserk;
    private final String key;

    Job(JsonNode json) {
      op = json.path("op").asText();
      version = json.path("version").asText();
      kind = json.has("type") ? json.get("type").asText() : json.path("purpose").asText();
      payload = json.path("payload").asText();
      footer = json.path("footer").asText();
      implicit = json.path("implicit").asText();
      token = json.path("token").asText();
      paserk = json.path("paserk").asText();
      key = json.path("key").asText();
    }

    /** Such as "v4.local", or for PASERK jobs the version and the type. */
    public String feature() {
      return version + "." + kind;
    }

    public byte[] key() {
      return HexFormat.of().parseHex(key);
    }

    /** The secret key as the JDK's type for it. */
    public PrivateKey privateKey() throws Exception {
      byte[] raw = key();
      switch (version) {
        case "v1":
          AlgorithmIdentifier rsa =
              new AlgorithmIdentifier(PKCSObjectIdentifiers.rsaEncryption, DERNull.INSTANCE);
          byte[] info = new PrivateKeyInfo(rsa, ASN1Primitive.fromByteArray(raw)).getEncoded();
          return KeyFactory.getInstance("RSA").generatePrivate(new PKCS8EncodedKeySpec(info));
        case "v3":
          return KeyFactory.getInstance("EC", BOUNCY_CASTLE)
              .generatePrivate(new ECPrivateKeySpec(new BigInteger(1, raw), p384()));
        default:
          // the usual PKCS#8 header, then the seed
          byte[] seed =
              HexFormat.of().parseHex("302e020100300506032b657004220420" + key.substring(0, 64));
          return KeyFactory.getInstance("Ed25519").generatePrivate(new PKCS8EncodedKeySpec(seed));
      }
    }

    /** The public key as the JDK's type for it. */
    public PublicKey publicKey() throws Exception {
      byte[] raw = key();
      switch (version) {
        case "v1":
          return KeyFactory.getInstance("RSA").generatePublic(new X509EncodedKeySpec(raw));
        case "v3":
          return KeyFactory.getInstance("EC", BOUNCY_CASTLE)
              .generatePublic(new ECPublicKeySpec(p384().getCurve().decodePoint(raw), p384()));
        default:
          byte[] info = HexFormat.of().parseHex("302a300506032b6570032100" + key);
          return KeyFactory.getInstance("Ed25519").generatePublic(new X509EncodedKeySpec(info));
      }
    }
  }

  private static ECNamedCurveParameterSpec p384() {
    return ECNamedCurveTable.getParameterSpec("secp384r1");
  }

  public static byte[] compress(ECPublicKey key) {
    return p384()
        .getCurve()
        .createPoint(key.getW().getAffineX(), key.getW().getAffineY())
        .getEncoded(true);
  }

  public static Map<String, Object> token(String token) {
    return answer("token", token);
  }

  public static Map<String, Object> payload(String payload) {
    return answer("payload", payload);
  }

  public static Map<String, Object> paserk(String paserk) {
    return answer("paserk", paserk);
  }

  public static Map<String, Object> key(byte[] key) {
    return answer("key", HexFormat.of().formatHex(key));
  }

  private static Map<String, Object> answer(String name, String value) {
    Map<String, Object> answer = new LinkedHashMap<>();
    answer.put(name, value);
    return answer;
  }

  public static void serve(Adapter adapter) throws Exception {
    PrintStream output = new PrintStream(System.out, true, StandardCharsets.UTF_8);
    BufferedReader input =
        new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
    for (String line; (line = input.readLine()) != null; ) {
      JsonNode json = JSON.readTree(line);
      Map<String, Object> answer;
      try {
        answer = adapter.answer(new Job(json));
      } catch (Exception | LinkageError problem) {
        answer = answer("error", problem.toString());
        if (problem instanceof Unsupported) {
          answer.put("unsupported", true);
        }
      }
      answer.put("id", json.get("id").asInt());
      output.println(JSON.writeValueAsString(answer));
    }
  }
}
