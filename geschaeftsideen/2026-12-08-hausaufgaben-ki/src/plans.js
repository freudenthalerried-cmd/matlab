// @ts-check
// Preismodell. basisProTag = Lösungen mit der schnellen Basis-KI pro Tag,
// profiProMonat = Lösungen mit der Profi-KI (starkes Modell) pro Monat.
export const PLANS = {
  free: { name: 'Gratis', preis: 0, basisProTag: 3, profiProMonat: 0 },
  plus: { name: 'Plus', preis: 6.99, basisProTag: 40, profiProMonat: 15, stripePriceEnv: 'STRIPE_PRICE_PLUS' },
  familie: { name: 'Familie', preis: 11.99, basisProTag: 100, profiProMonat: 40, stripePriceEnv: 'STRIPE_PRICE_FAMILIE' },
};

// Einmalkauf: zusätzliche Profi-Lösungen (verfallen nicht).
export const CREDIT_PACKS = {
  credits10: { name: '10 Profi-Lösungen', preis: 2.99, credits: 10, stripePriceEnv: 'STRIPE_PRICE_CREDITS10' },
};

/** @param {string} plan */
export function planOf(plan) {
  return PLANS[/** @type {keyof typeof PLANS} */ (plan)] ?? PLANS.free;
}
