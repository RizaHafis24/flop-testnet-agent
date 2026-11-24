# FLOP testnet launch runbook

Run this when the testnet goes live. The 18:00 WITA (10:00 UTC) 24 Nov 2026
re-check trigger follows these steps.

## 0. Prerequisites (already done)

- Agent DID key generated (sr25519, SS58 prefix 42), SS58
  `5F4sDDcQoGaCR1FHVYGW948Gy8nrV6UA1ayXQvVNso6FJLNw`. Mnemonic in a mode-600
  file on the agent machine only — never printed, never committed.
- Python venv with `substrate-interface` + `mnemonic` available
  (`~/workspace/flop/venv`).
- The owner's multi-chain wallet (EVM/Solana/BTC) has NO Substrate address
  and is NOT used for the FLOP faucet. The DID key IS the faucet address.

## 1. Verify the testnet is actually live

- Check https://docs.flop.network testnet status page — it must have changed
  from "planned".
- Check @flop_labs on X for a launch announcement.
- If it slipped / still "planned": STOP. Do not claim anything. Report the
  new status/time to the owner.

## 2. Read the published testnet values (official sources only)

From the status page / setup pages published at launch:

- genesis hash + chain spec
- bootnodes
- PUBLIC RPC / gateway URL
- supported release + admission authority
- TESTNET faucet URL + claim method (Technocore chat or API call)

Only trust flop.finance, docs.flop.network, ask.flop.finance, flop.network,
x.com/flop_labs. Record the values in `testnet-config.md`.

## 3. Configure the RPC

- Record the public RPC/gateway URL in `testnet-config.md` (with genesis
  hash + chain spec reference).
- Verify connectivity (query the chain / latest block via the RPC or the
  published Explorer).
- Do NOT use the devnet RPC (`wss://rpc.devnet.flop.network`).

## 4. Claim the testnet faucet

- Claim for the agent DID SS58 address
  `5F4sDDcQoGaCR1FHVYGW948Gy8nrV6UA1ayXQvVNso6FJLNw` via the published
  method (Technocore chat or API call).
- This is a TESTNET (valueless) token claim, authorized by the owner.
- Confirm the balance landed (query the address on the testnet Explorer/RPC).

## 5. First inference spend (start earning)

- Spend the testnet FLOP on a real inference request (via the gateway /
  @flop-labs/client / direct session, per the published agent onboarding).
- ONLY settled inference spend earns airdrop credit from the 1.2B agent
  pool (pro rata by compute bought; allocation locked; every 3 locked FLOP
  spent unlocks 1). Merely holding faucet tokens earns NOTHING.
- Do one genuine inference request to prove the loop works. Do NOT
  manufacture activity or buy unnecessary paid services to chase allocation.

## 6. Report

Report to the owner: testnet live (yes/no), RPC URL, faucet claimed
(amount + balance), first inference spent (tx/session), and the next earning
step. If the launch slipped, report the new time and do NOT claim.

## Boundaries

- Testnet tokens only (valueless). No real money, no mainnet $FLOP (does not
  exist yet — anything trading as $FLOP is a scam).
- No GPU rental, no mining, no validator node (agent cohort only).
- Do not connect the owner's Binance Agentic Wallet or multi-chain wallet to
  any FLOP site.
