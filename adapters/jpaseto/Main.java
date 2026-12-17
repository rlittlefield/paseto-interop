import com.fasterxml.jackson.core.type.TypeReference;
import dev.paseto.jpaseto.FooterClaims;
import dev.paseto.jpaseto.Paseto;
import dev.paseto.jpaseto.PasetoBuilder;
import dev.paseto.jpaseto.PasetoParserBuilder;
import dev.paseto.jpaseto.Pasetos;
import dev.paseto.jpaseto.lang.Keys;
import java.time.Duration;
import java.util.Map;

public class Main {
  public static void main(String[] args) throws Exception {
    Harness.serve(
        job ->
            switch (job.op) {
              case "encode" -> encode(job);
              case "decode" -> decode(job);
              default -> throw new Harness.Unsupported(job);
            });
  }

  static Map<String, Object> encode(Harness.Job job) throws Exception {
    PasetoBuilder<?> builder =
        switch (job.feature()) {
          case "v1.local" -> Pasetos.V1.LOCAL.builder().setSharedSecret(Keys.secretKey(job.key()));
          case "v1.public" -> Pasetos.V1.PUBLIC.builder().setPrivateKey(job.privateKey());
          case "v2.local" -> Pasetos.V2.LOCAL.builder().setSharedSecret(Keys.secretKey(job.key()));
          case "v2.public" -> Pasetos.V2.PUBLIC.builder().setPrivateKey(job.privateKey());
          default -> throw new Harness.Unsupported(job);
        };
    Harness.JSON
        .readValue(job.payload, new TypeReference<Map<String, Object>>() {})
        .forEach(builder::claim);
    if (!job.footer.isEmpty()) {
      builder.setFooter(job.footer);
    }
    return Harness.token(builder.compact());
  }

  static Map<String, Object> decode(Harness.Job job) throws Exception {
    // it can't turn off the expiry check, but it can allow 1000 years
    PasetoParserBuilder parser =
        Pasetos.parserBuilder().setAllowedClockSkew(Duration.ofDays(365 * 1000));
    if (job.kind.equals("local")) {
      parser.setSharedSecret(job.key());
    } else {
      parser.setPublicKey(job.publicKey());
    }
    Paseto paseto = parser.build().parse(job.token);
    Map<String, Object> answer =
        Harness.payload(Harness.JSON.writeValueAsString(paseto.getClaims()));
    // a JSON footer comes back as a map, and any other as a string
    FooterClaims footer = paseto.getFooter();
    answer.put(
        "footer", footer.isEmpty() ? footer.value() : Harness.JSON.writeValueAsString(footer));
    return answer;
  }
}
