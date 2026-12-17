import { createRequire } from 'node:module'
import { Unsupported, serve } from './harness.mjs'

// The ES module build fetches its WebAssembly, so Node.js uses the CommonJS one.
const require = createRequire(import.meta.url)
const modules = { v3: require('paseto-wasm/v3'), v4: require('paseto-wasm/v4') }

const extras = (job) => [job.footer || undefined, job.implicit || undefined]

function encode(job) {
  const name = `${job.purpose === 'local' ? 'encrypt' : 'sign'}_${job.version}_${job.purpose}`
  return { token: modules[job.version][name](job.key, job.payload, ...extras(job)) }
}

function decode(job) {
  const name = `${job.purpose === 'local' ? 'decrypt' : 'verify'}_${job.version}_${job.purpose}`
  return { payload: modules[job.version][name](job.key, job.token, ...extras(job)) }
}

function paserkEncode(job) {
  const m = modules[job.version]
  if (!m) throw new Unsupported(`no ${job.version}`)
  const v = job.version === 'v3' ? 'v3_' : ''
  const id = { lid: 'local', sid: 'secret', pid: 'public' }[job.type]
  return { paserk: id ? m[`get_${v}${id}_key_id`](job.key) : m[`key_to_paserk_${v}${job.type}`](job.key) }
}

function paserkDecode(job) {
  const m = modules[job.version]
  if (!m) throw new Unsupported(`no ${job.version}`)
  return { key: m[`paserk_${job.version === 'v3' ? 'v3_' : ''}${job.type}_to_key`](job.paserk) }
}

await serve({ encode, decode, 'paserk-encode': paserkEncode, 'paserk-decode': paserkDecode })
