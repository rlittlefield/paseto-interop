import Paseto from 'paseto.js'
import { serve } from './harness.mjs'

const protocols = { v1: Paseto.V1, v2: Paseto.V2 }

async function key(Kind, job) {
  const made = new Kind(new protocols[job.version]())
  // v1 public and secret keys are PEM
  await made.inject(job.version === 'v1' && job.pem ? job.pem : Buffer.from(job.key, 'hex'))
  return made
}

async function encode(job) {
  const protocol = new protocols[job.version]()
  if (job.purpose === 'local') {
    return { token: await protocol.encrypt(job.payload, await key(Paseto.SymmetricKey, job), job.footer) }
  }
  return { token: await protocol.sign(job.payload, await key(Paseto.PrivateKey, job), job.footer) }
}

async function decode(job) {
  const protocol = new protocols[job.version]()
  if (job.purpose === 'local') {
    return { payload: await protocol.decrypt(job.token, await key(Paseto.SymmetricKey, job), job.footer) }
  }
  return { payload: await protocol.verify(job.token, await key(Paseto.PublicKey, job), job.footer) }
}

await serve({ encode, decode })
