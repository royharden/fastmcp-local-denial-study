# FastMCP local denial study

This standalone Python exercise models one authorization rule with synthetic data. When an operation requires scopes, a request is denied if any required scope is missing. The model returns the missing scopes as denial reasons. The three fixed cases cover empty grants, unrelated grants, and partial grants. Each checks the exact missing scopes.

Run the assertions from the repository root with Python 3.10 or newer.

```sh
python -B -m unittest -v
```

The exercise uses only the Python standard library. The assertions run in memory and verify the synthetic rule. They make no claim about enforcement by the FastMCP SDK or a deployed server.

The exercise draws its subject from the authorization study of [PrefectHQ/fastmcp at `1cce9a7`](https://github.com/PrefectHQ/fastmcp/tree/1cce9a74394bdec169c368b44864c0bc9f515e87). The FastMCP reference is distributed under its [Apache-2.0 license](https://github.com/PrefectHQ/fastmcp/blob/1cce9a74394bdec169c368b44864c0bc9f515e87/LICENSE).
