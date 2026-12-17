import { LocalProtocol, PublicProtocol } from 'paseto'
import * as v1Local from 'paseto/v1/local'
import * as v1Public from 'paseto/v1/public'
import * as v2Local from 'paseto/v2/local'
import * as v2Public from 'paseto/v2/public'
import * as v3Local from 'paseto/v3/local'
import * as v3Public from 'paseto/v3/public'
import * as v4Local from 'paseto/v4/local'
import * as v4Public from 'paseto/v4/public'
import { Unsupported, b64, serve, text, utf8 } from './harness.mjs'

const factories = (module, names) => names.map((name) => module[name + 'Factory']).filter(Boolean)
const local = (m) =>
  new LocalProtocol(...factories(m, ['ImportKey', 'ExportKey', 'KeyID', 'Encrypt', 'Decrypt']))
const open = (m) =>
  new PublicProtocol(
    ...factories(m, [
      'ImportPublicKey', 'ExportPublicKey', 'PublicKeyID',
      'ImportSecretKey', 'ExportSecretKey', 'SecretKeyID', 'Sign', 'Verify',
    ]),
  )
const protocols = {
  v1: { local: local(v1Local), public: open(v1Public) },
  v2: { local: local(v2Local), public: open(v2Public) },
  v3: { local: local(v3Local), public: open(v3Public) },
  v4: { local: local(v4Local), public: open(v4Public) },
}

// Keys only come in as PASERK.
const paserk = (version, kind, key) => `k${version[1]}.${kind}.${b64(key)}`
const options = (job) => ({
  ...(job.footer && { footer: utf8(job.footer) }),
  ...(job.implicit && { implicitAssertion: utf8(job.implicit) }),
})

async function encode(job) {
  const p = protocols[job.version][job.purpose]
  const settings = { ...options(job), addIssuedAt: false }
  const claims = JSON.parse(job.payload)
  if (job.purpose === 'local') {
    const key = await p.ImportKey(paserk(job.version, 'local', job.key))
    return { token: await p.Encrypt(key, claims, settings) }
  }
  const key = await p.ImportSecretKey(paserk(job.version, 'secret', job.key))
  return { token: await p.Sign(key, claims, settings) }
}

async function decode(job) {
  const p = protocols[job.version][job.purpose]
  // some official vectors expired in 2022, or have no expiry
  const settings = { ...options(job), clockTolerance: 1e9, allowNonExpiring: true }
  let result
  if (job.purpose === 'local') {
    const key = await p.ImportKey(paserk(job.version, 'local', job.key))
    result = await p.Decrypt(key, job.token, settings)
  } else {
    const key = await p.ImportPublicKey(paserk(job.version, 'public', job.key))
    result = await p.Verify(key, job.token, settings)
  }
  return { payload: JSON.stringify(result.claims), footer: text(result.footer) }
}

async function write(version, type, key) {
  const p = protocols[version]
  if (type === 'local') return p.local.ExportKey(await p.local.ImportKey(key, { extractable: true }))
  if (type === 'public') return p.public.ExportPublicKey(await p.public.ImportPublicKey(key))
  return p.public.ExportSecretKey(await p.public.ImportSecretKey(key, { extractable: true }))
}

async function paserkEncode(job) {
  const source = { lid: 'local', sid: 'secret', pid: 'public' }[job.type]
  if (!source) return { paserk: await write(job.version, job.type, paserk(job.version, job.type, job.key)) }
  const p = protocols[job.version]
  const from = paserk(job.version, source, job.key)
  // v2 and v4 IDs, like v2.local and v4.local, need BLAKE2b from a separate backend
  if (!(job.type === 'lid' ? p.local.KeyID : p.public.PublicKeyID)) {
    throw new Unsupported(`no built-in ${job.version} ${job.type}`)
  }
  if (job.type === 'lid') {
    return { paserk: await p.local.KeyID(from) }
  }
  return { paserk: await (job.type === 'sid' ? p.public.SecretKeyID(from) : p.public.PublicKeyID(from)) }
}

async function paserkDecode(job) {
  const again = await write(job.version, job.type, job.paserk)
  return { key: Buffer.from(again.split('.')[2], 'base64url').toString('hex') }
}

await serve({ encode, decode, 'paserk-encode': paserkEncode, 'paserk-decode': paserkDecode })
