// @ts-check
import Stripe from 'stripe';
import { PLANS, CREDIT_PACKS } from './plans.js';
import { setPlan, setPlanByCustomer, addCredits } from './db.js';

export const stripe = process.env.STRIPE_SECRET_KEY ? new Stripe(process.env.STRIPE_SECRET_KEY) : null;
const BASE = process.env.BASE_URL || 'http://localhost:3000';

/** @param {import('./db.js').User} user @param {string} produkt */
export async function checkout(user, produkt) {
  const abo = PLANS[/** @type {'plus'} */ (produkt)];
  const pack = CREDIT_PACKS[/** @type {'credits10'} */ (produkt)];
  const item = (produkt === 'plus' || produkt === 'familie') ? abo : pack;
  if (!item || !('stripePriceEnv' in item) || !item.stripePriceEnv) throw new Error('Unbekanntes Produkt');
  if (!stripe) return null;
  const price = process.env[item.stripePriceEnv];
  if (!price) throw new Error(`${item.stripePriceEnv} ist nicht gesetzt`);
  const session = await stripe.checkout.sessions.create({
    mode: pack ? 'payment' : 'subscription',
    line_items: [{ price, quantity: 1 }],
    client_reference_id: String(user.id),
    ...(user.stripe_customer ? { customer: user.stripe_customer } : { customer_email: user.email }),
    metadata: { produkt, user_id: String(user.id) },
    allow_promotion_codes: true,
    success_url: `${BASE}/app.html?bezahlt=1`,
    cancel_url: `${BASE}/app.html`,
  });
  return session.url;
}

/** @param {import('./db.js').User} user */
export async function portal(user) {
  if (!stripe || !user.stripe_customer) return null;
  const s = await stripe.billingPortal.sessions.create({ customer: user.stripe_customer, return_url: `${BASE}/app.html` });
  return s.url;
}

/** @type {import('express').RequestHandler} */
export async function webhook(req, res) {
  if (!stripe || !process.env.STRIPE_WEBHOOK_SECRET) return res.status(400).end();
  let event;
  try {
    event = stripe.webhooks.constructEvent(req.body, String(req.headers['stripe-signature']), process.env.STRIPE_WEBHOOK_SECRET);
  } catch {
    return res.status(400).send('Ungültige Signatur');
  }
  if (event.type === 'checkout.session.completed') {
    const s = event.data.object;
    const uid = Number(s.client_reference_id);
    const produkt = s.metadata?.produkt ?? '';
    const customer = typeof s.customer === 'string' ? s.customer : s.customer?.id ?? null;
    if (produkt in CREDIT_PACKS) addCredits(uid, CREDIT_PACKS[/** @type {'credits10'} */ (produkt)].credits);
    else if (produkt in PLANS) setPlan(uid, produkt, customer);
  } else if (event.type === 'customer.subscription.deleted') {
    const sub = event.data.object;
    setPlanByCustomer(typeof sub.customer === 'string' ? sub.customer : sub.customer.id, 'free');
  }
  res.json({ ok: true });
}
