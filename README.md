# mtu-overhead-planner

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Estimate usable tunnel MTU and TCP payload budgets from known encapsulation overhead.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Underlay MTU, explicit layer overhead, IP version and header options |
| Output | Inner MTU, TCP MSS and conservative data budget |
| Limits | No automatic path-MTU discovery or protocol overhead guessing. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py scenario.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Mtu #Networking #Python #Tcp #Tunneling #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Compute conservative tunnel payload MTU and TCP MSS budgets from explicit per-layer byte overhead.

## Usage (Python 3.10+)

```sh
python tool.py scenario.json
python -m unittest -v
```

Example JSON input:

```json
{
  "underlay_mtu": 1500,
  "overhead_layers": [
    {
      "name": "outer-ip",
      "bytes": 40
    },
    {
      "name": "transport",
      "bytes": 8
    },
    {
      "name": "tunnel",
      "bytes": 32
    }
  ],
  "inner_ip_version": 4,
  "inner_ip_options_bytes": 0,
  "tcp_options_bytes": 12
}
```

The underlay MTU is its maximum network-layer packet size, not an Ethernet frame size. Supply all encapsulation bytes that consume that budget, including outer IP, UDP, cryptographic expansion and worst-case padding as applicable. The tool does not guess protocol-specific overhead or discover path MTU. It reports remaining inner packet MTU, base TCP MSS (fixed IP and TCP headers only), and conservative maximum TCP data for the supplied optional/extension headers. IPv6 links normally require an inner MTU of at least 1280 bytes; the report flags a smaller budget rather than pretending it is safe. It makes no system changes.

## License
MIT. See LICENSE.
