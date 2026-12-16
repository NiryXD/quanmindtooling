# Build plan

quanmindtooling covers the discovery step of a PQC readiness assessment: find the quantum-vulnerable crypto on the wire and rank it. Inventory from containers and code is left to tools like PQCA/cbomkit-theia. quanmindtooling's CBOM output is meant to merge with theirs.

## v0.1: active scanner

| Module | Job |
|---|---|
| `targets.py` | Parse hosts, `host:port`, CIDR blocks and `-iL` files. Cap the host count. Label each target public or internal from its resolved IP, with an `--exposure` override. |
| `tls.py` | Build the TLS 1.3 ClientHello by hand, because the stdlib `ssl` module can't report the negotiated group. Offer `X25519MLKEM768` and fall back to classical. Parse ServerHello, HelloRetryRequest and alerts. The ML-KEM key share must have every coefficient below q=3329, or FIPS 203 servers reject it. |
| `ssh.py` | Swap banners, read the server's `KEXINIT` and parse its name-lists. |
| `certs.py` | Fetch the leaf certificate and parse its key and signature algorithm OIDs with `cryptography`. |
| `classify.py` | Turn probe results into P0–P2 findings, each with a plain-English fix. |
| `report.py` / `cbom.py` | Output as a table, JSON or CycloneDX 1.6 CBOM. |
| `cli.py` | Flags, concurrency, connection rate limit, `--fail-on` exit codes for CI. |

### Priority rules (draft)

- **P0:** classical-only key exchange on a public endpoint, or the PQC handshake is broken.
- **P1:** classical-only key exchange on an internal endpoint. RSA keys under 2048 bits. Only TLS 1.1 or older.
- **P2:** PQC is supported but the server prefers classical. The certificate uses a quantum-vulnerable signature.

### Tests

- Unit tests with hand-built ServerHello, HelloRetryRequest, alert and KEXINIT bytes.
- A local TLS server with a throwaway certificate for an end-to-end test.
- One manual check against a public endpoint known to support ML-KEM.

## Later

- STARTTLS (SMTP, IMAP, Postgres) and IKEv2 probes
- Read passive Zeek `ssl.log` and `ssh.log` to cover east-west traffic without active probing
- Merge CBOMs from cbomkit-theia
- Kubernetes exposure from NP-Guard, so internal services reachable from outside get ranked higher
- An HTML report for clients
