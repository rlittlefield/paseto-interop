import java.time.Instant
import kotlinx.serialization.json.Json
import kotlinx.serialization.json.JsonArray
import kotlinx.serialization.json.JsonElement
import kotlinx.serialization.json.JsonNull
import kotlinx.serialization.json.JsonObject
import kotlinx.serialization.json.JsonPrimitive
import kotlinx.serialization.json.booleanOrNull
import kotlinx.serialization.json.doubleOrNull
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive
import kotlinx.serialization.json.longOrNull
import net.aholbrook.paseto.*
import net.aholbrook.paseto.protocol.Version
import net.aholbrook.paseto.protocol.key.AsymmetricPublicKey
import net.aholbrook.paseto.protocol.key.AsymmetricSecretKey
import net.aholbrook.paseto.protocol.key.KeyPair
import net.aholbrook.paseto.protocol.key.SymmetricKey

private val REGISTERED = setOf("iss", "sub", "aud", "jti", "exp", "nbf", "iat")

fun main() = Harness.serve { job ->
    when (job.op) {
        "encode" -> Harness.token(service(job).encode(tokenFrom(job), job.implicit))
        "decode" -> {
            val expected = if (job.footer.isEmpty()) null else footerFrom(job.footer)
            val token = service(job).decode(job.token, expected, job.implicit)
            Harness.payload(claimsOf(token).toString()).also { it["footer"] = textOf(token.footer) }
        }
        else -> throw Harness.Unsupported(job)
    }
}

fun service(job: Harness.Job): TokenService {
    val version = Version.valueOf(job.version.uppercase())
    val purpose = when {
        job.kind == "local" -> {
            val key = SymmetricKey.ofRawBytes(job.key(), version)
            Purpose.Local { key }
        }
        job.op == "encode" -> {
            val secret = AsymmetricSecretKey.ofRawBytes(
                if (version == Version.V1) job.privateKey().encoded else job.key(),
                version,
            )
            val pair = KeyPair(secret, AsymmetricPublicKey.fromSecretKey(secret))
            Purpose.Public { pair }
        }
        else -> {
            val pair = KeyPair(null, AsymmetricPublicKey.ofRawBytes(job.key(), version))
            Purpose.Public { pair }
        }
    }
    return tokenService(version, purpose) {
        rules {
            issuedInPast = null
            notExpired = null
        }
    }
}

fun tokenFrom(job: Harness.Job): Token {
    val all = Json.parseToJsonElement(job.payload).jsonObject
    fun text(name: String) = all[name]?.jsonPrimitive?.content
    return token {
        issuer = text("iss")
        subject = text("sub")
        audience = text("aud")
        tokenId = text("jti")
        expiresAt = text("exp")?.let(Instant::parse)
        notBefore = text("nbf")?.let(Instant::parse)
        issuedAt = text("iat")?.let(Instant::parse)
        claims { for ((name, value) in all) if (name !in REGISTERED) put(name, claim(value)) }
        if (job.footer.isNotEmpty()) footer(footerFrom(job.footer))
    }
}

fun claimsOf(token: Token): JsonObject {
    val registered = mapOf(
        "iss" to token.issuer,
        "sub" to token.subject,
        "aud" to token.audience,
        "jti" to token.tokenId,
        "exp" to token.expiresAt?.toString(),
        "nbf" to token.notBefore?.toString(),
        "iat" to token.issuedAt?.toString(),
    )
    return JsonObject(
        registered.filterValues { it != null }.mapValues { JsonPrimitive(it.value) } +
            token.claims.mapValues { json(it.value) },
    )
}

/** JSON footers have their own type in this library. */
fun footerFrom(text: String): Footer {
    if (!text.startsWith("{")) return footer(text)
    val all = Json.parseToJsonElement(text).jsonObject
    return footer {
        keyId = all["kid"]?.jsonPrimitive?.content
        claims { for ((name, value) in all) if (name != "kid") put(name, claim(value)) }
    }
}

fun textOf(footer: Footer): String = when (footer) {
    is StringFooter -> footer.value
    is ClaimFooter -> {
        val keyId = footer.keyId?.let { mapOf("kid" to JsonPrimitive(it)) } ?: emptyMap()
        JsonObject(keyId + footer.claims.mapValues { json(it.value) }).toString()
    }
}

fun json(claim: ClaimElement): JsonElement = when (claim) {
    is ClaimNull -> JsonNull
    is ClaimArray -> JsonArray(claim.map { json(it) })
    is ClaimObject -> JsonObject(claim.mapValues { json(it.value) })
    is ClaimPrimitive -> Json.parseToJsonElement(claim.toString())
}

fun claim(json: JsonElement): ClaimElement = when (json) {
    is JsonNull -> ClaimNull
    is JsonArray -> claimArray { json.forEach { add(claim(it)) } }
    is JsonObject -> claimObject { json.forEach { (name, value) -> put(name, claim(value)) } }
    is JsonPrimitive -> when {
        json.isString -> primitiveValue(json.content)
        json.booleanOrNull != null -> primitiveValue(json.booleanOrNull)
        json.longOrNull != null -> primitiveValue(json.longOrNull)
        else -> primitiveValue(json.doubleOrNull)
    }
}
