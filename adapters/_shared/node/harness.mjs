// Answers the jobs in adapters/PROTOCOL.md using an object of functions, one for each op.
import { createInterface } from 'node:readline'

export class Unsupported extends Error {}

export const bytes = (hex) => new Uint8Array(Buffer.from(hex, 'hex'))
export const hex = (data) => Buffer.from(data).toString('hex')
export const utf8 = (text) => new Uint8Array(Buffer.from(text, 'utf8'))
export const text = (data) => (typeof data === 'string' ? data : Buffer.from(data).toString('utf8'))
export const b64 = (hexKey) => Buffer.from(hexKey, 'hex').toString('base64url')

export async function serve(ops) {
  for await (const line of createInterface({ input: process.stdin })) {
    const job = JSON.parse(line)
    let answer
    try {
      if (!ops[job.op]) throw new Unsupported(`no ${job.op}`)
      answer = await ops[job.op](job)
    } catch (e) {
      answer = { error: e instanceof Error ? `${e.name}: ${e.message}` : String(e) }
      if (e instanceof Unsupported) answer = { error: e.message, unsupported: true }
    }
    process.stdout.write(JSON.stringify({ id: job.id, ...answer }) + '\n')
  }
}
