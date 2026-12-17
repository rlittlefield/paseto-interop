# frozen_string_literal: true

require_relative '../_shared/harness'
require 'paseto'

# Its secret keys are the 32-byte seed, and its tokens are binary strings.
encode = lambda do |job|
  key = bytes(job['key'])
  token = if job['purpose'] == 'local'
            Paseto::V2::Local::Key.new(key).encrypt(job['payload'].b, job['footer'].b)
          else
            Paseto::V2::Public::SecretKey.new(key[0, 32]).sign(job['payload'].b, job['footer'].b)
          end
  { token: text(token) }
end

decode = lambda do |job|
  key = bytes(job['key'])
  payload = if job['purpose'] == 'local'
              Paseto::V2::Local::Key.new(key).decrypt(job['token'], job['footer'].b)
            else
              Paseto::V2::Public::PublicKey.new(key).verify(job['token'], job['footer'].b)
            end
  { payload: text(payload) }
end

serve('encode' => encode, 'decode' => decode)
