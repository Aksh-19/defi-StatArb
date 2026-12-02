# MEV, sandwiches, flash loans

- MEV: profit from ordering transactions. Sandwich = buy before the victim,
  victim executes at worse price, sell after. Max loss ≈ slippage tolerance, so
  amountOutMinimum is a hard cap (tighter = more reverts, fewer losses).
- Arbitrum: no public mempool; ordering by priority fee (PGA) per current docs
  (after Timeboost, April 2025). Verify before relying on this.
- Flash loans: uncollateralised loan repaid within one transaction. Used for
  same-block arbitrage. Not usable for us: our profit realises over hours, so
  we hold a position with our own capital.
- Atomicity still matters: do all swaps in one transaction.