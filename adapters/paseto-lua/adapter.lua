local json = require "cjson"
local paseto = require "paseto.v2.core"

local function raw(hex)
  return (hex:gsub("..", function(byte) return string.char(tonumber(byte, 16)) end))
end

local function run(job)
  if job.version ~= "v2" or not (job.op == "encode" or job.op == "decode") then
    return { error = "only v2 tokens", unsupported = true }
  end
  local is_local = job.purpose == "local"
  if job.op == "encode" then
    local make = is_local and paseto.encrypt or paseto.sign
    local token, problem = make(raw(job.key), job.payload, job.footer)
    return token and { token = token } or { error = problem or "failed" }
  end
  local read = is_local and paseto.decrypt or paseto.verify
  local payload, problem = read(raw(job.key), job.token, job.footer)
  return payload and { payload = payload } or { error = problem or "rejected" }
end

for line in io.lines() do
  local job = json.decode(line)
  local ok, answer = pcall(run, job)
  if not ok then answer = { error = tostring(answer) } end
  answer.id = job.id
  print(json.encode(answer))
  io.flush()
end
