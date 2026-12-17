import * as paseto from 'paseto-ts/v4'
import { b64, serve } from './harness.mjs'

const options = (job) => ({
  ...(job.footer && { footer: job.footer }),
  ...(job.implicit && { assertion: job.implicit }),
})

function encode(job) {
  const settings = { ...options(job), addIat: false, addExp: false }
  return job.purpose === 'local'
    ? { token: paseto.encrypt(`k4.local.${b64(job.key)}`, job.payload, settings) }
    : { token: paseto.sign(`k4.secret.${b64(job.key)}`, job.payload, settings) }
}

function decode(job) {
  // without this it rejects the official vectors, which expired in 2022
  const settings = { ...(job.implicit && { assertion: job.implicit }), validatePayload: false }
  const { payload, footer } =
    job.purpose === 'local'
      ? paseto.decrypt(`k4.local.${b64(job.key)}`, job.token, settings)
      : paseto.verify(`k4.public.${b64(job.key)}`, job.token, settings)
  return {
    payload: JSON.stringify(payload),
    ...(footer && { footer: typeof footer === 'string' ? footer : JSON.stringify(footer) }),
  }
}

await serve({ encode, decode })
