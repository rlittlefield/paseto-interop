defmodule Adapter.MixProject do
  use Mix.Project

  def project, do: [app: :adapter, version: "0.0.0", deps: [{:paseto, "== 1.5.0"}]]

  # for reading RSA keys
  def application, do: [extra_applications: [:public_key]]
end
