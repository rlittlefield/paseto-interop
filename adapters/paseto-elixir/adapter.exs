defmodule Adapter do
  def answer(%{"op" => "encode"} = job) do
    case Paseto.generate_token(job["version"], job["purpose"], job["payload"], key(job), job["footer"]) do
      {:error, problem} -> %{error: inspect(problem)}
      token -> %{token: token}
    end
  end

  def answer(%{"op" => "decode"} = job) do
    case Paseto.parse_token(job["token"], key(job)) do
      {:ok, token} -> %{payload: token.payload, footer: token.footer || ""}
      {:error, problem} -> %{error: inspect(problem)}
    end
  end

  def answer(job), do: %{error: "no #{job["op"]}", unsupported: true}

  # The library takes RSA keys as :crypto.generate_key/2 makes them: lists of numbers as binaries.
  defp key(%{"version" => "v1", "purpose" => "public", "op" => "encode"} = job) do
    {:RSAPrivateKey, _, n, e, d, p1, p2, e1, e2, c, _} =
      :public_key.der_decode(:RSAPrivateKey, raw(job))

    Enum.map([e, n, d, p1, p2, e1, e2, c], &:binary.encode_unsigned/1)
  end

  defp key(%{"version" => "v1", "purpose" => "public"} = job) do
    info = :public_key.der_decode(:SubjectPublicKeyInfo, raw(job))
    {:RSAPublicKey, n, e} = :public_key.der_decode(:RSAPublicKey, elem(info, 2))
    Enum.map([e, n], &:binary.encode_unsigned/1)
  end

  defp key(job), do: raw(job)

  defp raw(job), do: Base.decode16!(job["key"], case: :lower)
end

# generate_token looks these up by name, so they have to be loaded
Code.ensure_loaded!(Paseto.V1)
Code.ensure_loaded!(Paseto.V2)
{:ok, _} = Application.ensure_all_started(:public_key)

for line <- IO.stream(:stdio, :line) do
  job = JSON.decode!(line)

  answer =
    try do
      Adapter.answer(job)
    rescue
      problem -> %{error: Exception.message(problem)}
    catch
      kind, problem -> %{error: inspect({kind, problem})}
    end

  IO.puts(JSON.encode!(Map.put(answer, :id, job["id"])))
end
