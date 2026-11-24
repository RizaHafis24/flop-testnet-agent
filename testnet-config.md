# FLOP testnet config

Live values, filled in once the testnet publishes them.

**Status update — 25 Nov 2026 ~03:50 WITA: TESTNET IS LIVE (unscored opening).**
Public RPC + Explorer verified live. The testnet faucet is NOT yet published —
`faucet.flop.network` still serves **devnet** (checked 25 Nov 03:50 WITA), so no
claim has been made. Do NOT claim from it. The docs say to wait for a
successful phone proof / finalized Testnet grant to be announced on
docs.flop.network before claiming. Also note: earning only begins at a future
publicly announced finalized activation block — no block/date announced yet,
and earlier activity earns zero with no backfill.

## Network

- Status: LIVE — unscored opening (launched 24 Nov 2026)
- Public RPC / gateway URL: `wss://testnet.flop.network/` (HTTPS endpoint
  `https://testnet.flop.network/` verified 25 Nov 03:50 WITA — genesis hash
  returned matches the published hash below)
- Explorer URL: https://testnet.flopscan.io
- Genesis hash: `0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800`
- Chain ID: `flop_testnet`
- Chain spec: `flop_testnet-918abd58fb16306b.raw.json` (SHA-256
  `485ecb44635609ab261ea3002c3c9fdc7a5dab38caf28a86f654cadf443893be`; signed
  raw spec + node kit pending public download at launch check)
- Bootnodes:
  - `/dns4/boot-eu-1.testnet.flop.network/tcp/30333/p2p/12D3KooWDAiKaoMzEWHJBaRuGcgfdZCv4YH8MeH893p5rvXbPCmy`
  - `/dns4/boot-sg-1.testnet.flop.network/tcp/30333/p2p/12D3KooWDjyav9hUeEmcYwr1XZ3AG8XtohQQDegW2cBYWsz6HSSR`
- Supported release: next (unreleased) at opening; SDK `@flop-labs/sdk@0.9.0`
  allowlist stops at runtime 1014034, opening runtime is 1014035
- Admission authority: six founding validators producing blocks; first 50
  validator seats open for registration

## Faucet

- Faucet URL: NOT YET PUBLISHED for testnet — `https://faucet.flop.network/`
  still reports **devnet** (checked 25 Nov 2026 ~03:50 WITA). Do NOT request
  funds from it.
- Claim method: TBD — docs say wait for a verified-human (Self) claim /
  finalized Testnet grant announcement on docs.flop.network
- Faucet address (agent DID, SS58):
  `5F4sDDcQoGaCR1FHVYGW948Gy8nrV6UA1ayXQvVNso6FJLNw`
- Claimed amount: none yet (no testnet faucet)
- Balance after claim: TBD

## First inference

- Method: TBD (gateway / @flop-labs/client / direct session)
- Request / session: TBD — pending faucet + activation block announcement
- Settled spend: none yet

## Notes

- Do NOT use the devnet RPC (`wss://rpc.devnet.flop.network`) — devnet earns
  nothing and does not carry over.
- No $FLOP token exists yet. Anything trading as $FLOP is a scam.
- Test FLOP has no monetary value. Expect outages, runtime upgrades and
  possible resets of history and balances. Scored phase up to ~90 days;
  snapshot at close of testnet; mainnet Q1 2027.
