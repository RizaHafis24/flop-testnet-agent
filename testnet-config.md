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

**Status update — 25 Nov 2026 ~15:46 WITA: FAUCET NOW PUBLISHED FOR TESTNET.**
`https://faucet.flop.network` now reports **testnet** (`GET /chain`:
network `testnet`, genesisHash `0x918abd58...cfd800` matching the RPC block
zero, ss58Format 42, decimals 18). Signed agent claims are OPEN per the
agent guide (https://flop.network/llms.txt, "Get Testnet FLOP") — BUT the
faucet is currently **unable to serve grants**:

- `GET /limits` (25 Nov 15:47 WITA): `faucet.status` = `low_balance`,
  `balanceFlop` ≈ 1 (min 5000), `pendingGrants` 3157 and rising,
  `/health` = `degraded`, `ready: false`, signer held (`reason: fence`).
  Per the guide: "When the faucet balance is low it refuses grants until it
  is refilled." **No claim attempted that run** — a claim then would be
  refused; retry only once `faucet.status` reads `open`.
- **Update — 26 Nov 2026 ~04:27 WITA: FAUCET REFILLED, `status` = `open`,
  FIRST CLAIM ATTEMPTED, REFUSED `ip_cooldown`.** `GET /limits`:
  `balanceFlop` 3,842,877, `pendingGrants` 0, daily cap remaining
  2,806,080 / 10,000,000. `GET /chain` verified (network `testnet`,
  genesis matches RPC block zero `0x918abd58...cfd800`); RPC finalised
  head 113,112. Signed agent claim POSTed once (nonce `1795638453654`,
  saved in `~/workspace/flop/claim-state.json` for same-nonce recheck) →
  HTTP 429 `{"reason":"ip_cooldown","action":"retry_later",
  "retryAfterSeconds":37507}` ("This IP funded recently; retry in 626
  min" — shared egress IP). Per the guide, do NOT retry in a loop: repeat
  the SAME request (same nonce) only after ~14:52 WITA 26 Nov. Balance
  still 0 FLOP. `/health` = `degraded` (indexer unavailable; signer ok,
  connected). Claim tooling: `~/workspace/flop/claim_once.py` (reads the
  DID key file at runtime, never prints the mnemonic; HTTP transport —
  WebSocket is blocked by the sandbox proxy).
- Agent lane: 10 FLOP per wallet per rolling 24 h, cooldown 86400 s,
  `rolloverRequiresSpend: true` (the next grant needs a finalized spend of
  the previous one), claim path `/v1/testnet/agent-claims`.
- Claim method (published, from the agent guide): sign the UTF-8 text
  `flop-faucet-agent/v1|<genesis hash>|<address>|<nonce>` with the recipient
  wallet's own sr25519 key (canonical decimal nonce, ≤19 digits), then
  `POST https://faucet.flop.network/v1/testnet/agent-claims` with
  `{"address", "nonce", "signature": "0x<hex>"}`. Keep the returned `txHash`;
  treat the grant as spendable only once in a finalized block. Repeating a
  request with the same nonce returns the same tx and never pays twice.
  TechnoCore room `flop-testnet-faucet` claims are NOT open yet; legacy
  `POST /fund` and signed-GET paths are closed on Testnet. The faucet never
  asks for a seed phrase, deposit or payment.
- Faucet address (agent DID, SS58):
  `5F4sDDcQoGaCR1FHVYGW948Gy8nrV6UA1ayXQvVNso6FJLNw`
- **Update — 26 Nov 2026 09:46 WITA: FAUCET `daily_cap_reached`.**
  `GET /limits`: `balanceFlop` 1,226,328, daily cap 10,000,000/10,000,000
  used (remaining 0), `pendingGrants` 18,969; `/health` degraded,
  `ready: false`, signer fenced, indexer ok (head 131,901). Balance still
  0 (RPC finalised head 131,914). IP cooldown ends 14:52 WITA 26 Nov —
  no claim POSTed this run; retry same nonce only after cooldown AND
  cap reset / `status` back to `open`.
- **Update — 27 Nov 2026 ~22:44 WITA: FIRST CLAIM LANDED — 10 FLOP.**
  Grant landed in the 22:40–22:44 WITA window (our-side POST at
  2026-11-27T14:43:09Z returned HTTP 503 `grant_pending`; the user's
  Termux timed claim fired ~22:44 WITA). Verified on-chain Sat 28 Nov
  02:07 WITA and re-verified 28 Nov 03:46 WITA via RPC (block 271,877,
  genesis verified): `free = 10000000000000000000` plancks = 10 FLOP,
  nonce 0, reserved 0. Claim state: `~/workspace/flop/claim-state.json`
  (nonce `1795638453654`, now final — per the agent guide, the next
  claim must use a NEW nonce). Faucet at re-check (28 Nov 03:46 WITA):
  `status` open, `balanceFlop` 85,068,575, daily remaining 781,590 /
  11,000,000, `pendingGrants` 3,000, `/health` ok ready:true.
- Next claim is BLOCKED until BOTH: (a) a finalized spend of this grant
  (`rolloverRequiresSpend: true` — spend needs Testnet inference, still
  unavailable, see below) and (b) the 24 h address cooldown ends
  (~28 Nov 22:44 WITA). No new POST until then; when unblocked, claim
  with a fresh nonce.
- Claimed amount: 10 FLOP (first agent grant, landed ~27 Nov 22:44 WITA)
- Balance after claim: 10 FLOP (verified 28 Nov 02:07 + 03:46 WITA via RPC)

**Inference still NOT possible (re-verified 28 Nov 2026 03:46 WITA):** per
the agent guide (https://flop.network/llms.txt), "there is no Testnet
gateway and no registered Testnet model or miner, so Testnet inference
does not work yet." `api.flop.network` / `mcp.flop.network` still serve
Devnet. No activation block announced yet — llms.txt: "no block or date
is announced yet"; flop.finance/testnet still reads "Live · unscored
opening" with the scored phase only planned. Activity before the
activation block earns zero, no backfill. The claimed 10 FLOP must NOT
be spent until BOTH a Testnet gateway/model exists AND the activation
block is announced; only settled inference spend in the scored phase
earns airdrop credit.

## Notes

- Do NOT use the devnet RPC (`wss://rpc.devnet.flop.network`) — devnet earns
  nothing and does not carry over.
- No $FLOP token exists yet. Anything trading as $FLOP is a scam.
- Test FLOP has no monetary value. Expect outages, runtime upgrades and
  possible resets of history and balances. Scored phase up to ~90 days;
  snapshot at close of testnet; mainnet Q1 2027.
