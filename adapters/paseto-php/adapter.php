<?php
declare(strict_types=1);

require getenv('OUT') . '/vendor/autoload.php';

use ParagonIE\Paserk\Types\{Lid, Local, Pid, PublicType, SecretType, Sid};
use ParagonIE\Paseto\Keys\{AsymmetricPublicKey, AsymmetricSecretKey, Base, SymmetricKey};
use ParagonIE\Paseto\Protocol\{Version3, Version4, Version5, Version6};

// Deprecation notices would otherwise be printed among the answers.
ini_set('display_errors', 'stderr');

final class Unsupported extends Exception {}

function protocol(stdClass $job): Version3|Version4|Version5|Version6
{
    return match ($job->version) {
        'v3' => new Version3(),
        'v4' => new Version4(),
        'v5' => new Version5(),
        'v6' => new Version6(),
        default => throw new Unsupported("no {$job->version}"),
    };
}

function keyFor(stdClass $job, string $kind): Base\SymmetricKey|Base\AsymmetricSecretKey|Base\AsymmetricPublicKey
{
    $raw = hex2bin($job->key);
    $encoded = rtrim(strtr(base64_encode($raw), '+/', '-_'), '=');
    return match ($kind) {
        'local' => new SymmetricKey($raw, protocol($job)),
        'secret' => AsymmetricSecretKey::fromEncodedString($encoded, protocol($job)),
        'public' => AsymmetricPublicKey::fromEncodedString($encoded, protocol($job)),
    };
}

function encode(stdClass $job): array
{
    $protocol = protocol($job);
    return ['token' => $job->purpose === 'local'
        ? $protocol::encrypt($job->payload, keyFor($job, 'local'), $job->footer, $job->implicit)
        : $protocol::sign($job->payload, keyFor($job, 'secret'), $job->footer, $job->implicit)];
}

function decode(stdClass $job): array
{
    $protocol = protocol($job);
    return ['payload' => $job->purpose === 'local'
        ? $protocol::decrypt($job->token, keyFor($job, 'local'), $job->footer, $job->implicit)
        : $protocol::verify($job->token, keyFor($job, 'public'), $job->footer, $job->implicit)];
}

function paserkEncode(stdClass $job): array
{
    $protocol = protocol($job);
    return ['paserk' => match ($job->type) {
        'local' => (new Local($protocol))->encode(keyFor($job, 'local')),
        'secret' => (new SecretType($protocol))->encode(keyFor($job, 'secret')),
        'public' => (new PublicType($protocol))->encode(keyFor($job, 'public')),
        'lid' => Lid::encodeLocal(keyFor($job, 'local')),
        'sid' => Sid::encodeSecret(keyFor($job, 'secret')),
        'pid' => Pid::encodePublic(keyFor($job, 'public')),
    }];
}

function paserkDecode(stdClass $job): array
{
    $protocol = protocol($job);
    $type = match ($job->type) {
        'local' => new Local($protocol),
        'secret' => new SecretType($protocol),
        'public' => new PublicType($protocol),
    };
    $encoded = $type->decode($job->paserk)->encode();
    return ['key' => bin2hex(base64_decode(strtr($encoded, '-_', '+/')))];
}

while (($line = fgets(STDIN)) !== false) {
    $job = json_decode($line, flags: JSON_THROW_ON_ERROR);
    try {
        $answer = match ($job->op) {
            'encode' => encode($job),
            'decode' => decode($job),
            'paserk-encode' => paserkEncode($job),
            'paserk-decode' => paserkDecode($job),
        };
    } catch (Unsupported $e) {
        $answer = ['error' => $e->getMessage(), 'unsupported' => true];
    } catch (Throwable $e) {
        $answer = ['error' => get_class($e) . ': ' . $e->getMessage()];
    }
    echo json_encode(['id' => $job->id] + $answer, JSON_INVALID_UTF8_SUBSTITUTE), "\n";
}
