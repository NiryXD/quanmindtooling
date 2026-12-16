# quanmindtooling

**Status: scaffold.** The CLI installs and runs, but it doesn't scan anything yet. See [docs/PLAN.md](docs/PLAN.md).

quanmindtooling checks which of your network endpoints still use key exchange that a quantum computer could break, and ranks what to fix first.

Attackers can record encrypted traffic today and decrypt it once quantum computers are large enough. This is called "harvest now, decrypt later". The fix is hybrid post-quantum key exchange (for example `X25519MLKEM768` in TLS 1.3, or `mlkem768x25519-sha256` in SSH). quanmindtooling tells you where that fix is missing.

## What it will do

- **TLS:** send a single ClientHello that offers hybrid ML-KEM and record what the server picks. The result is one of: preferred, supported but not preferred, unsupported, or broken (the large ClientHello is dropped while a classical one gets through, which usually means a middlebox problem).
- **SSH:** read the server's key-exchange list and look for ML-KEM or sntrup761 hybrids.
- **Certificates:** record the key type and signature algorithm (RSA, ECDSA, ML-DSA, and so on).
- **Triage:** rank each finding P0 to P2. Public endpoints with classical-only key exchange come first.
- **Output:** a terminal table, JSON, or a CycloneDX 1.6 CBOM (Cryptographic Bill of Materials).

quanmindtooling only completes the first step of a handshake. It never sends application data and never tries to log in.

## Install (development)

```sh
python -m venv .venv
. .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
quanmindtooling --version
pytest
```

## Planned usage

```sh
quanmindtooling example.com 10.0.0.0/24 --ports 443,22,8443
quanmindtooling -iL targets.txt --format cbom -o client.cbom.json
```

## Only scan what you're authorized to scan

Get written permission before scanning anything you don't own. For client work, that means a signed agreement and rules of engagement that list the exact IP ranges, the testing windows and an emergency contact.

## License

Apache-2.0. See [LICENSE](LICENSE).
