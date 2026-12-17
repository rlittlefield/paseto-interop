import { Unsupported, bytes, hex, serve, text, utf8 } from '../_shared/node/harness.mjs'

const source = `${process.env.OUT}/source/sandbox/src`
const paseto = await import(`${source}/paseto.js`)
const { parseKey, toPaserk } = await import(`${source}/keys.js`)

function check(job) {
  if (!Object.hasOwn(paseto.VERSIONS, job.version)) throw new Unsupported(`no ${job.version}`)
}

await serve({
  encode(job) {
    check(job)
    const create = job.purpose === 'local' ? paseto.encrypt : paseto.sign
    return {
      token: create(job.version, bytes(job.key), utf8(job.payload), utf8(job.footer), utf8(job.implicit)),
    }
  },

  decode(job) {
    check(job)
    const read = job.purpose === 'local' ? paseto.decrypt : paseto.verify
    const message = read(job.version, bytes(job.key), job.token, utf8(job.implicit))
    if (message === null) throw new Error('wrong key, or the token was changed')
    return { payload: text(message), footer: text(paseto.parse(job.token).f) }
  },

  'paserk-encode'(job) {
    check(job)
    if (job.type.endsWith('id')) throw new Unsupported('no key IDs')
    return { paserk: toPaserk(job.version, job.type, bytes(job.key)) }
  },

  'paserk-decode'(job) {
    check(job)
    return { key: hex(parseKey(job.paserk, job.version, [job.type]).key) }
  },
})
