# mtu-overhead-planner

Created and owned by Shoukhin.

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
