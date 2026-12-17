# frozen_string_literal: true

# Answers the jobs in adapters/PROTOCOL.md using a hash of lambdas, one for each op.
require 'json'

class Unsupported < StandardError; end

def bytes(hex) = [hex].pack('H*')
def hex(data) = data.unpack1('H*')
def text(data) = data.dup.force_encoding(Encoding::UTF_8)

def serve(ops)
  $stdout.sync = true
  $stdin.set_encoding(Encoding::UTF_8)
  $stdin.each_line do |line|
    job = JSON.parse(line)
    begin
      raise Unsupported, "no #{job['op']}" unless ops[job['op']]

      answer = ops[job['op']].call(job)
    rescue Unsupported => e
      answer = { error: e.message, unsupported: true }
    rescue StandardError, NotImplementedError, LoadError => e
      answer = { error: "#{e.class}: #{e.message}".scrub }
    end
    puts JSON.generate({ id: job['id'] }.merge(answer))
  end
end
