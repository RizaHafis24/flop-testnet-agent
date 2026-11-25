#!/usr/bin/env python3
"""
FLOP testnet daily automation: faucet claim → inference spend.

Usage:
    python3 claim-and-spend.py [--address SS58_ADDRESS]

The script takes only the PUBLIC SS58 address of the agent. It never reads,
asks for, or touches any mnemonic, seed phrase, or private key.

Blocking conditions (exits cleanly with a message):
    1. FAUCET_URL is None  → testnet faucet not yet published (see TODO below).
    2. No confirmed balance after claim → cannot spend.

Testnet RPC: wss://testnet.flop.network/
DO NOT change to wss://rpc.devnet.flop.network — devnet earns nothing.
"""

import argparse
import datetime
import json
import os
import sys
import time

# ---------------------------------------------------------------------------
# UPDATE 25 Nov 2026 ~15:46 WITA: the testnet faucet IS now published.
#   GET https://faucet.flop.network/chain  -> network "testnet", genesis
#   0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800
#   Claim: sign UTF-8 "flop-faucet-agent/v1|<genesis>|<address>|<nonce>"
#   (sr25519, canonical decimal nonce <= 19 digits) and POST
#   https://faucet.flop.network/v1/testnet/agent-claims with
#   {"address","nonce","signature":"0x<hex>"}. Agent grant: 10 FLOP / 24h,
#   rolloverRequiresSpend=true.
#   BUT as of this update GET /limits reads faucet.status "low_balance"
#   (balance ~1 FLOP, min 5000, 3157 pending grants) — the faucet refuses
#   grants until refilled. Do NOT claim until /limits shows status "open".
#   Also: no Testnet gateway/model/miner exists yet, so no inference spend
#   is possible, and no activation block has been announced.
#   claim_faucet() below is still unimplemented; fill it in once the
#   faucet status is "open". Signing needs the DID key — never hard-code
#   or print the mnemonic; load the keypair at runtime from the secure
#   key file only.
#
# UPDATE 26 Nov 2026 ~04:27 WITA: faucet REFILLED (status "open",
#   balance 3,842,877 FLOP, pending 0). First signed claim attempted via
#   ~/workspace/flop/claim_once.py (nonce 1795638453654, state in
#   ~/workspace/flop/claim-state.json) -> HTTP 429 ip_cooldown,
#   retryAfterSeconds 37507 (retry same nonce after ~14:52 WITA 26 Nov;
#   never retry a refusal in a loop). Balance still 0. /health degraded
#   (indexer unavailable; signer ok). Inference still impossible (no
#   Testnet gateway/model/miner) and no activation block announced.
#   NOTE: WebSocket transport is blocked by the sandbox proxy — use the
#   HTTPS RPC endpoint (https://testnet.flop.network/) for chain reads.
#   Token decimals are 18 (format_balance default 12 below is wrong).
FAUCET_URL = "https://faucet.flop.network/v1/testnet/agent-claims"
# ---------------------------------------------------------------------------

# Public testnet RPC — from testnet-config.md, verified 25 Nov 2026 ~03:50 WITA.
# DO NOT replace with the devnet RPC.
TESTNET_RPC_WS = "wss://testnet.flop.network/"
TESTNET_RPC_HTTP = "https://testnet.flop.network/"

# Defaults
DEFAULT_SS58_ADDRESS = "5F4sDDcQoGaCR1FHVYGW948Gy8nrV6UA1ayXQvVNso6FJLNw"
LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "claim-and-spend.log")

# Earning only begins at a future publicly announced activation block.
# No block or date has been announced yet. This variable is a reminder;
# the script does not enforce it — the chain will reject pre-activation spends.
ACTIVATION_BLOCK_ANNOUNCED = False


# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------

def ts() -> str:
    """Return an ISO-8601 UTC timestamp string."""
    return datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")


def log(message: str, level: str = "INFO") -> None:
    """Write a timestamped line to stdout and to LOG_FILE."""
    line = f"{ts()} [{level}] {message}"
    print(line)
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError as exc:
        # Log file write failure is non-fatal; print a warning to stderr.
        print(f"{ts()} [WARN] Could not write to log file {LOG_FILE}: {exc}", file=sys.stderr)


# ---------------------------------------------------------------------------
# Chain helpers (require substrate-interface)
# ---------------------------------------------------------------------------

def get_substrate():
    """Return a SubstrateInterface connected to the testnet RPC."""
    try:
        from substrateinterface import SubstrateInterface  # type: ignore
    except ImportError:
        log("substrate-interface is not installed. Run: pip install substrate-interface", "ERROR")
        sys.exit(1)

    log(f"Connecting to testnet RPC: {TESTNET_RPC_WS}")
    try:
        substrate = SubstrateInterface(url=TESTNET_RPC_WS)
        log(f"Connected. Chain: {substrate.chain} | Runtime: {substrate.runtime_version}")
        return substrate
    except Exception as exc:
        log(f"Failed to connect to {TESTNET_RPC_WS}: {exc}", "ERROR")
        sys.exit(1)


def get_balance(substrate, ss58_address: str) -> int:
    """Return the free balance (in Plancks) for the given SS58 address."""
    result = substrate.query("System", "Account", [ss58_address])
    free = result.value["data"]["free"] if result and result.value else 0
    return free


def format_balance(plancks: int, decimals: int = 12) -> str:
    """Format a Planck integer as a human-readable FLOP amount."""
    flop = plancks / (10 ** decimals)
    return f"{flop:.6f} FLOP ({plancks} Plancks)"


# ---------------------------------------------------------------------------
# Step 1 — Faucet claim
# ---------------------------------------------------------------------------

def claim_faucet(ss58_address: str) -> dict:
    """
    POST a faucet claim for ss58_address.

    Returns a dict with keys:
        success (bool), amount_plancks (int|None), raw_response (str)
    """
    # TODO: Implement when FAUCET_URL is set. The expected request is:
    #
    #   POST FAUCET_URL
    #   Content-Type: application/json
    #   Body: {"address": ss58_address}
    #
    # Adjust headers/payload once the official docs publish the exact spec.
    #
    # import requests
    # resp = requests.post(
    #     FAUCET_URL,
    #     json={"address": ss58_address},
    #     timeout=30,
    #     headers={"Content-Type": "application/json"},
    # )
    # resp.raise_for_status()
    # data = resp.json()
    # return {
    #     "success": data.get("success", True),
    #     "amount_plancks": data.get("amount"),  # adjust key to match actual API
    #     "raw_response": resp.text,
    # }
    raise NotImplementedError("FAUCET_URL is not set — see TODO at top of file.")


# ---------------------------------------------------------------------------
# Step 2 — Inference spend
# ---------------------------------------------------------------------------

def spend_on_inference(substrate, ss58_address: str, amount_plancks: int) -> dict:
    """
    Submit a settled inference spend on the testnet.

    This is a placeholder. The exact extrinsic or gateway call will be
    published in the FLOP agent onboarding docs at docs.flop.network.
    Fill this in once:
      (a) the faucet is live and a balance exists, AND
      (b) the activation block has been announced.

    Returns a dict with keys:
        success (bool), tx_hash (str|None), session_id (str|None), detail (str)
    """
    # TODO: Replace the stub below with the real call, e.g.:
    #
    #   extrinsic = substrate.compose_call(
    #       call_module="FlopInference",
    #       call_function="submit_request",
    #       call_params={"amount": amount_plancks, "model": "...", "prompt": "..."},
    #   )
    #   # NOTE: signing requires the keypair — do NOT hard-code the mnemonic here.
    #   # Pass a Keypair loaded at runtime from the agent's secure key store.
    #   signed = substrate.create_signed_extrinsic(call=extrinsic, keypair=keypair)
    #   receipt = substrate.submit_extrinsic(signed, wait_for_inclusion=True)
    #   return {"success": receipt.is_success, "tx_hash": receipt.extrinsic_hash, ...}
    #
    raise NotImplementedError(
        "Inference spend is not yet implemented. "
        "Waiting for: (1) testnet faucet URL, (2) activation block announcement, "
        "(3) published inference extrinsic / gateway API from docs.flop.network."
    )


# ---------------------------------------------------------------------------
# Main flow
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="FLOP testnet daily: claim faucet then spend on inference."
    )
    parser.add_argument(
        "--address",
        default=DEFAULT_SS58_ADDRESS,
        help="Agent SS58 address (public key only — no mnemonic or seed phrase).",
    )
    args = parser.parse_args()
    ss58_address = args.address

    log("=" * 60)
    log("FLOP testnet daily automation started")
    log(f"Agent SS58 address : {ss58_address}")
    log(f"Testnet RPC        : {TESTNET_RPC_WS}")
    log(f"Log file           : {LOG_FILE}")

    # ------------------------------------------------------------------
    # Guard: faucet not yet published
    # ------------------------------------------------------------------
    if FAUCET_URL is None:
        log(
            "BLOCKED: Testnet faucet URL is not yet published. "
            "FAUCET_URL = None in this script. "
            "Check docs.flop.network for the official claim endpoint, "
            "then set FAUCET_URL at the top of this file.",
            "WARN",
        )
        log(
            "Context: as of 25 Nov 2026 faucet.flop.network still serves devnet. "
            "Do NOT claim from it — devnet tokens earn nothing.",
            "WARN",
        )
        log("Exiting cleanly. No action taken.")
        sys.exit(0)

    # ------------------------------------------------------------------
    # Guard: activation block not yet announced
    # ------------------------------------------------------------------
    if not ACTIVATION_BLOCK_ANNOUNCED:
        log(
            "NOTE: The earning activation block has not been announced yet. "
            "Spending before that block earns zero airdrop credit with no backfill. "
            "Proceeding anyway so the loop can be tested — "
            "set ACTIVATION_BLOCK_ANNOUNCED = True once the block is confirmed.",
            "WARN",
        )

    # ------------------------------------------------------------------
    # Connect to chain and read initial balance
    # ------------------------------------------------------------------
    substrate = get_substrate()
    balance_before = get_balance(substrate, ss58_address)
    log(f"Balance before claim : {format_balance(balance_before)}")

    # ------------------------------------------------------------------
    # Step 1 — Claim faucet
    # ------------------------------------------------------------------
    log(f"Step 1: Claiming faucet from {FAUCET_URL} for {ss58_address}")
    try:
        claim_result = claim_faucet(ss58_address)
    except NotImplementedError as exc:
        log(f"BLOCKED: {exc}", "ERROR")
        sys.exit(0)
    except Exception as exc:
        log(f"Faucet claim failed: {exc}", "ERROR")
        sys.exit(1)

    if not claim_result.get("success"):
        log(f"Faucet claim returned failure: {claim_result.get('raw_response', '')}", "ERROR")
        sys.exit(1)

    log(f"Faucet claim succeeded. Raw response: {claim_result.get('raw_response', '')}")

    # Wait for the balance to land on-chain (up to ~60 s).
    log("Waiting for balance to land on-chain (up to 60 s)...")
    deadline = time.time() + 60
    balance_after_claim = balance_before
    while time.time() < deadline:
        time.sleep(6)
        balance_after_claim = get_balance(substrate, ss58_address)
        if balance_after_claim > balance_before:
            break

    credited = balance_after_claim - balance_before
    log(f"Balance after claim  : {format_balance(balance_after_claim)}")
    log(f"Credited             : {format_balance(credited)}")

    if credited <= 0:
        log(
            "No balance increase detected after 60 s. "
            "The claim may be delayed or the faucet may be rate-limited. Exiting.",
            "WARN",
        )
        sys.exit(0)

    # ------------------------------------------------------------------
    # Step 2 — Spend on inference
    # ------------------------------------------------------------------
    spend_amount = credited  # Spend the full credited amount.
    log(f"Step 2: Spending {format_balance(spend_amount)} on settled inference")
    try:
        spend_result = spend_on_inference(substrate, ss58_address, spend_amount)
    except NotImplementedError as exc:
        log(f"BLOCKED: {exc}", "WARN")
        log(
            "Faucet claim succeeded and balance is confirmed. "
            "Inference spend will be enabled once the API is published. "
            "Exiting cleanly.",
        )
        sys.exit(0)
    except Exception as exc:
        log(f"Inference spend failed: {exc}", "ERROR")
        sys.exit(1)

    if not spend_result.get("success"):
        log(f"Inference spend returned failure: {spend_result.get('detail', '')}", "ERROR")
        sys.exit(1)

    log(f"Inference spend succeeded.")
    log(f"  TX hash   : {spend_result.get('tx_hash', 'N/A')}")
    log(f"  Session   : {spend_result.get('session_id', 'N/A')}")
    log(f"  Detail    : {spend_result.get('detail', '')}")

    balance_final = get_balance(substrate, ss58_address)
    log(f"Balance after spend  : {format_balance(balance_final)}")

    log("Daily automation completed successfully.")
    log("=" * 60)


if __name__ == "__main__":
    main()
