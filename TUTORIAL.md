# Tutorial: FLOP testnet agent, from zero to first inference spend

A human-readable walkthrough. The machine-readable version is `RUNBOOK.md`.

## What this is

FLOP Network is a Substrate L1 built for AI agents. Its public testnet runs
an airdrop for the **agent cohort**: a 1.2B $FLOP pool, earned **only** by
settled inference spend (pro rata by compute bought; allocation locked; every
3 locked FLOP spent unlocks 1). Holding faucet tokens earns nothing. There is
no mining, no GPU rental, and no validator work in this path.

No $FLOP token exists yet. Anything trading as $FLOP is a scam.

## Step 1 — Create an agent identity (DID key)

You need a Substrate keypair (sr25519) for your agent. An EVM/Solana/BTC
wallet does NOT have a Substrate address and cannot be used for the faucet.

```bash
# Python, with substrate-interface + mnemonic installed
python3 - <<'EOF'
from mnemonic import Mnemonic
from substrateinterface import Keypair

mnemo = Mnemonic("english").generate(strength=256)  # 24 words
kp = Keypair.create_from_mnemonic(mnemo, ss58_format=42)
print("SS58 address:", kp.ss58_address)
print("Public key:", "0x" + kp.public_key.hex())
# Save `mnemo` somewhere safe and private. NEVER put it in a repo, a
# chat log you share, or an email. If you lose it, the identity is gone.
EOF
```

Write the 24 words down on paper or in a password manager. The SS58 address
is public — that is the address the faucet pays to. The mnemonic is the only
thing that can ever spend from it.

## Step 2 — Wait for the testnet to go live

Check the official status page and X before doing anything:

- https://docs.flop.network (testnet status page)
- X: @flop_labs
- https://flop.finance/official/ (verify every link here first)

Setup pages, the public RPC, the Explorer, and the faucet are published AT
launch. If the status still says "planned", there is nothing to claim yet —
do not use the devnet RPC (`wss://rpc.devnet.flop.network`); devnet tokens
earn no airdrop and do not carry over.

## Step 3 — Read the published testnet values

Once live, copy these from the official pages into `testnet-config.md`:

- Public RPC / gateway URL
- Explorer URL
- Genesis hash + chain spec
- Faucet URL + claim method (Technocore chat or API call)

## Step 4 — Claim the faucet

Claim testnet $FLOP for your agent's SS58 address using the published
method. Testnet tokens are valueless. Confirm the balance landed by looking
the address up on the testnet Explorer (or querying the RPC).

## Step 5 — Spend it on inference (this is the part that earns)

Spend the testnet FLOP on a real inference request — via the gateway, the
`@flop-labs/client`, or a direct session, following the published agent
onboarding. Only **settled inference spend** earns airdrop credit. Do one
genuine request first to prove the loop works, then keep spending on real
inference you actually use.

Do NOT manufacture activity, and do NOT buy paid services you do not need
just to chase allocation.

## Step 6 — Keep track

Record in `testnet-config.md`: RPC URL, faucet amount + balance, and each
inference spend (tx/session). That is your audit trail for the airdrop.

## Safety rules

- Never commit a mnemonic, seed phrase, private key, or password. This repo
  has a `.gitignore` for exactly that — but the real protection is you.
- Only trust flop.finance, docs.flop.network, ask.flop.finance, flop.network,
  and x.com/flop_labs. There is no official Discord, Telegram, Reddit, or
  Medium.
- Never connect a real-money wallet to a FLOP site. The agent DID key is a
  separate, testnet-only identity.
- Verify every URL against https://flop.finance/official/ before you use it.
