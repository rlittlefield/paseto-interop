import * as kit from 'paseto-kit'
import { Unsupported, bytes, hex, serve, text } from './harness.mjs'

const versions = {
  v3: { ...kit.v3, local: kit.V3LocalKey, secret: kit.V3SecretKey, public: kit.V3PublicKey },
  v4: { ...kit, local: kit.LocalKey, secret: kit.SecretKey, public: kit.PublicKey },
}
const options = (job) => ({
  ...(job.footer && { footer: job.footer }),
  ...(job.implicit && { assertion: job.implicit }),
})

function encode(job) {
  const v = versions[job.version]
  return job.purpose === 'local'
    ? { token: v.encrypt(new v.local(bytes(job.key)), job.payload, options(job)) }
    : { token: v.sign(new v.secret(bytes(job.key)), job.payload, options(job)) }
}

function decode(job) {
  const v = versions[job.version]
  const { payload, footer } =
    job.purpose === 'local'
      ? v.decrypt(new v.local(bytes(job.key)), job.token, options(job))
      : v.verify(new v.public(bytes(job.key)), job.token, options(job))
  return { payload: typeof payload === 'string' ? payload : JSON.stringify(payload), footer: text(footer) }
}

function paserkEncode(job) {
  const v = versions[job.version]
  if (!v) throw new Unsupported(`no ${job.version}`)
  const id = { lid: 'local', sid: 'secret', pid: 'public' }[job.type]
  const key = new v[id ?? job.type](bytes(job.key))
  return { paserk: id ? v.keyId(key) : v.toPaserk(key) }
}

function paserkDecode(job) {
  const v = versions[job.version]
  if (!v) throw new Unsupported(`no ${job.version}`)
  return { key: hex(v.fromPaserk(job.paserk).bytes) }
}

await serve({ encode, decode, 'paserk-encode': paserkEncode, 'paserk-decode': paserkDecode })
