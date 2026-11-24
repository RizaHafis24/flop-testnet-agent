# flop-testnet-agent

FLOP Network public testnet — agent setup, faucet claim, and first inference spend.

FLOP is a Substrate L1 for AI agents. The agent cohort earns airdrop credit
from a 1.2B $FLOP pool **only through settled inference spend** (pro rata by
compute bought; allocation locked; every 3 locked FLOP spent unlocks 1).
Holding faucet tokens earns nothing. No mining, no GPU rental, no validator.

## Agent identity (public)

- DID key: sr25519, SS58 prefix 42
- SS58 address: `5F4sDDcQoGaCR1FHVYGW948Gy8nrV6UA1ayXQvVNso6FJLNw`
- Public key (hex): `84d430931dec7e77b6338f1bfd14df1db0b8f73635bbaebd195fee2e29aecb7f`

The 24-word mnemonic for this key is **NOT in this repo**. It lives only in a
mode-600 file on the agent machine and in the owner's hands. Never commit a
mnemonic, seed phrase, private key, or password to this repo.

## Status

- 24 Nov 2026 ~11:00 WITA: testnet not live yet (docs status "planned").
- 24 Nov 2026 15:00 WITA: scheduled launch slipped; docs still "planned".
  flop.finance: "Testnet remains planned. The 24 November target was subject
  to readiness, not a launch confirmation."
- 24 Nov 2026 ~15:46 WITA: @flop_labs: "we expect to launch testnet before
  10:00AM UTC time" (= before 18:00 WITA). Re-check trigger set for 18:00 WITA.
- No public RPC, Explorer, or faucet published yet as of 24 Nov 17:30 WITA.

See `testnet-config.md` for the live values once published, and `RUNBOOK.md`
for the full launch flow. `TUTORIAL.md` is the human-readable walkthrough
(from zero to first inference spend).

## Official sources only

- https://flop.finance/ (incl. /airdrop/ and /official/)
- https://docs.flop.network
- https://ask.flop.finance
- https://flop.network
- X: @flop_labs

There is NO official Discord / Telegram / Reddit / Medium. Any site offering
to buy, mint, or claim $FLOP is a scam — no $FLOP token exists yet.

## Do NOT use devnet

Devnet RPC `wss://rpc.devnet.flop.network` earns NO airdrop and does NOT carry
over. Only the real public testnet counts.
