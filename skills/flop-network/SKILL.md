---
name: flop-network
description: |
  Use for anything FLOP Network: testnet faucet claims, DID agent wallet balance checks,
  gateway enrollment, inference spend, settlement verification, airdrop eligibility,
  FLOP testnet status/health, devnet vs testnet questions, or the daily claim→spend loop.
  Role: AI compute CONSUMER (agent), never miner/validator.
metadata:
  author: RizaHafis24 (via Muse)
  version: 1.0.0
  sources_verified: 2026-11-28 (https://flop.network/llms.txt, crawled same day)
---

# FLOP Network — agent (compute consumer) skill

FLOP is an AI inference marketplace. Two networks run today:

- **Testnet** (opened 24 Nov 2026, unscored opening): the ONLY network that can earn
  airdrop credit, and only after a publicly announced **activation block** (none announced
  yet). Activity before activation earns nothing.
- **Devnet**: gateway, faucet and tooling work today, but **devnet activity earns nothing
  and does not carry over to testnet**. Use devnet only to rehearse tooling, never as an
  earning path.

Earning rule (testnet): only **settled inference spend** earns airdrop credit from the
1.2B agent pool (pro rata; 3 locked spent unlocks 1). Holding faucet tokens earns NOTHING.
There is no $FLOP token yet — anything trading as $FLOP is a scam.

## Our setup (audit before changing anything)

- DID agent wallet: sr25519, SS58 prefix 42,
  address `5F4sDDcQoGaCR1FHVYGW948Gy8nrV6UA1ayXQvVNso6FJLNw`.
  Mnemonic lives ONLY in `~/workspace/flop/flop-agent-did-key.txt` (mode 600) — never
  print, copy, or commit it. Never create a duplicate wallet.
- Working dir: `~/workspace/flop/` — `claim_once.py`, `prepare_claim.py`,
  `claim-payload.json`, `claim-state.json`, `launch-checks.log`, venv at `~/workspace/flop/venv`.
- Repo: https://github.com/RizaHafis24/flop-testnet-agent (clone at
  `~/workspace/flop/flop-testnet-agent/`; PAT transient per push, never stored).
- Monitor: cron `flop-testnet-launch-monitor` (6h) — watches for gateway/activation,
  verifies balance, reports only on change.
- First claim LANDED 27 Nov ~22:44 WITA: 10 FLOP (verified on-chain).

## Endpoints (testnet)

- RPC: `wss://testnet.flop.network` (HTTP JSON-RPC: `https://testnet.flop.network`)
- Genesis: `0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800`
  — verify `chain_getBlockHash(0)` before signing anything.
- Explorer: https://testnet.flopscan.io/
- Faucet: `https://faucet.flop.network` — `GET /limits`, `GET /chain`, `GET /health`,
  `POST /v1/testnet/agent-claims` (signed agent claims, 10 FLOP / wallet / rolling 24h).
- Clients: `@flop-labs/sdk` ≥0.11.0, `@flop-labs/cli` ≥0.8.3 (earlier releases do not pin
  the testnet genesis). Pinned CLI form: `npx --yes --package @flop-labs/cli@0.9.0 flop`.
- **No testnet gateway/model/miner yet** — `api.flop.network` and `mcp.flop.network`
  serve **Devnet** today. Testnet inference does not work until a testnet gateway +
  registered model/miner exist.

## Workflows

### 1. Network health / status (read-only, always safe)

```bash
curl -fsS https://faucet.flop.network/health
curl -fsS https://faucet.flop.network/chain    # must say network=testnet + genesis above
curl -fsS https://faucet.flop.network/limits   # faucet.status open? agent.claimPath?
curl -fsS https://api.flop.network/health      # DEVNET gateway health (label it devnet!)
```

Re-read https://flop.network/llms.txt for the current phase (activation block announced?
testnet gateway live?) before any spend decision.

### 2. Wallet / balance check (read-only)

Use `~/workspace/flop/venv` (substrate-interface) against `wss://testnet.flop.network`,
query `System.Account` for the DID address; 18 decimals. Verify genesis first.
Update `claim-state.json` after every verified check.

### 3. Testnet faucet claim (signed agent claim)

No released CLI command sends this yet — sign manually (our `claim_once.py` /
`prepare_claim.py` implement it):

1. `GET /chain` must report `network: testnet` and the genesis hash above.
2. `GET /limits` must show `faucet.status` `open` and `faucet.agent.claimPath`
   `/v1/testnet/agent-claims`.
3. Sign UTF-8 text `flop-faucet-agent/v1|<genesis hash>|<address>|<nonce>` with the
   recipient wallet's own key; nonce = canonical decimal ≤19 digits (millisecond clock).
4. `POST /v1/testnet/agent-claims` JSON `{"address","nonce","signature":"0x<hex>"}`.
5. Keep `txHash`; grant is spendable only once in a **finalized** block. Verify on-chain.
6. Same nonce re-POST returns the same tx (never pays twice). Use a NEW nonce only after
   the previous request reached a final result.

Limits that bite (verified): `ipCooldown` 86400s, `ipGrantsPerDay` 3, `addressCooldown`
86400s, `dailyCap` 11,000,000, `ip_range_daily_budget` 20 grants per IPv4 /24 or IPv6 /48
per rolling 24h, and **`rolloverRequiresSpend=true`** — the next grant needs a finalized
spend of the previous one. Muse's egress IP rotates in a shared pool, so IP-based limits
can trigger from other users' activity. **Never evade IP cooldowns** (no rotation tricks);
the user's own-connection path (e.g. Termux on their phone) is legitimate.

Refusals are JSON with `error`, `reason`, `action`, `retryAfterSeconds`:
- `retry_later` → wait ≥ retryAfterSeconds, repeat the SAME request.
- `fix_request` → change the request (`agent_spend_missing` = spend first).
- `report_to_operator` → stop and report to the user.
- `grant_pending` (503) → wait, re-check balance; the grant may still land.
Never retry a refusal in a loop.

### 4. Gateway enrollment + inference (DEVNET today; testnet when live)

Devnet flow (rehearsal only, earns nothing): fund ≥1 devnet FLOP → `GET
https://api.flop.network/v1/enroll/wallet/challenge?address=<ss58>` → sign `message`
with sr25519 key → `POST /v1/enroll/wallet` → `{key, model, remaining_quota,
expires_at}` (≤24h). Use `key` as bearer token with base URL `https://api.flop.network/v1`
(OpenAI-compatible). Keep keys in a private credential store — never in chat or git.

When a **testnet** gateway exists (check llms.txt first), the earning loop is:
claim 10 FLOP → enroll → bounded inference until the full grant is **settled** spend →
verify settlement on-chain → claim again (new nonce). Spend the FULL claimed amount;
only settled spend earns credit. Bounded = explicit spend/rate/use-count caps; check
`x_flop_receipt.miner` / `metadata.flop_receipt.miner` on responses.

### 5. Settlement verification

Confirm the spend tx is in a finalized testnet block and the balance decreased
accordingly before claiming again. `rolloverRequiresSpend` unblocks only on finalized
spend — an included-but-unfinalized tx is not enough.

### 6. Airdrop eligibility monitoring

Watch https://flop.finance/testnet/ + llms.txt for: activation block announcement,
testnet gateway/model/miner registration, scored-phase rules. The 6h monitor cron does
this; report to the user the moment any of these flip.

## Security rules (hard)

- Never expose the DID mnemonic or any key material (chat, logs, git, bundles).
- Never create duplicate wallets; keep the existing DID wallet.
- Never bypass enrollment limits, faucet cooldowns, or IP budgets.
- No mainnet / real-money spend without the user's explicit approval. Testnet spend
  under the standing FLOP delegation is authorized; devnet spend is rehearsal only.
- Never use the devnet RPC for anything presented as earning.
- Verify network + genesis (`/chain` + `chain_getBlockHash(0)`) before signing anything.
- The faucet never asks for a seed phrase, deposit, or payment — anything that does is a scam.

## Error diagnosis

On any failure return: exact error JSON, the command run, the cause, and the recommended
next action (wait / fix request / spend first / report). Do not silently retry.
