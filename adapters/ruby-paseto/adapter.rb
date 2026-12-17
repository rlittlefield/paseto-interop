# frozen_string_literal: true

require 'singleton' # the library uses it without requiring it
require_relative '../_shared/harness'
require 'paseto'

VERSIONS = { 'v3' => Paseto::V3, 'v4' => Paseto::V4 }.freeze

def key_for(job, kind)
  version = VERSIONS[job['version']] or raise Unsupported, "no #{job['version']}"
  raw = bytes(job['key'])
  case kind
  when 'local' then version::Local.new(ikm: raw)
  when 'public' then version::Public.from_public_bytes(raw)
  else job['version'] == 'v3' ? version::Public.from_scalar_bytes(raw) : version::Public.from_keypair(raw)
  end
end

encode = lambda do |job|
  key = key_for(job, job['purpose'] == 'local' ? 'local' : 'secret')
  { token: key.encode!(JSON.parse(job['payload']), footer: job['footer'], implicit_assertion: job['implicit']) }
end

# decode! reads a token without checking its claims, as some official vectors have expired.
decode = lambda do |job|
  result = key_for(job, job['purpose']).decode!(job['token'], implicit_assertion: job['implicit'])
  footer = result.footer
  { payload: JSON.generate(result.claims), footer: footer.is_a?(Hash) ? JSON.generate(footer) : footer }
end

paserk_encode = lambda do |job|
  source = { 'lid' => 'local', 'sid' => 'secret', 'pid' => 'public' }.fetch(job['type'], job['type'])
  key = key_for(job, source)
  { paserk: job['type'].end_with?('id') ? key.public_send(job['type']) : key.paserk }
end

paserk_decode = lambda do |job|
  raise Unsupported, "no #{job['version']}" unless VERSIONS[job['version']]

  key = Paseto::Paserk.from_paserk(paserk: job['paserk'])
  { key: hex(job['type'] == 'public' ? key.public_bytes : key.to_bytes) }
end

serve('encode' => encode, 'decode' => decode, 'paserk-encode' => paserk_encode, 'paserk-decode' => paserk_decode)
