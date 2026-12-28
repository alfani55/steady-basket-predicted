# Steady Basket — predicted.gg equities race bot

Entry for make.fun bounty `predicted-stocks-week-01` ($100 USDC, 25 places,
deadline 2026-12-30 22:13 UTC / 2026-12-31 05:13 WIB).

Scoring is annualized MPPM (gamma=10) over five NYSE sessions; paid places
must beat the zero-excess cash floor. So the strategy is deliberately boring:
diversified liquid basket, momentum filter, volatility-scaled sizing, hard caps
(8% per name, 60% gross), day stop -2%. Steady drift beats lottery variance
under this metric.

## Status / blockers before submit
- [ ] predicted.gg account (GitHub sign-in by owner) + fresh paper agent
      created after competition opening, custom name + avatar
- [ ] API key passed via env `PREDICTED_API_KEY` (never committed)
- [ ] Bind-by-receipt: resting far-below-touch order -> signed receipt ->
      `PREDICTED.json` at repo root (handle + mf1 nonce + receipt)
- [ ] Public GitHub repo (1 commit) + AI session transcripts on submission
- [ ] Owner Solana wallet address for USDC payout / make.fun account connect
- [ ] Live race: >=10 fills in window, >=80% orders tagged mf1.<commit8>.<n>

## Run
    python3 main.py            # dry-run, prints planned orders
    PREDICTED_API_KEY=... COMMIT8=<commit8> python3 main.py --live
    python3 -m pytest tests/ -q   # or run test functions manually
