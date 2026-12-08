// @ts-check
// KI-Router: Stufe 1 "Basis" (Claude Haiku 5.5, sehr günstig) löst den Schulstoff bis zur Matura.
// Kommt sie nicht weiter (geringe Sicherheit / Spezialstoff), eskaliert sie an Stufe 2 "Profi"
// (Claude Opus 5.5 mit hoher Denktiefe). Beides läuft über die Anthropic-API.
import Anthropic from '@anthropic-ai/sdk';
import { zodOutputFormat } from '@anthropic-ai/sdk/helpers/zod';
import { betaZodOutputFormat } from '@anthropic-ai/sdk/helpers/beta/zod';
import { z } from 'zod';
import { LEHRPLAN } from './lehrplan.js';

export const MODELS = {
  basis: { id: 'claude-haiku-5-5', inUsd: 0.10, outUsd: 0.50 },
  profi: { id: 'claude-opus-5-5', inUsd: 4.0, outUsd: 20.0 },
};

export const DEMO = process.env.DEMO_MODE === '1' || !process.env.ANTHROPIC_API_KEY;
const client = DEMO ? null : new Anthropic();

export const Loesung = z.object({
  erkannt: z.boolean().describe('false, wenn auf dem Bild keine Schulaufgabe lesbar ist'),
  fach: z.string().describe('z.B. Mathematik, Deutsch, Englisch, Physik'),
  thema: z.string().describe('konkretes Thema, z.B. "Lineare Gleichungen"'),
  stufe: z.enum(['vs', 'sek1', 'sek2', 'uni']),
  aufgabe: z.string().describe('Aufgabentext, wörtlich vom Foto abgeschrieben'),
  tipps: z.array(z.string()).describe('2–3 Hinweise, die zur Lösung führen, ohne sie zu verraten'),
  schritte: z.array(z.object({ titel: z.string(), erklaerung: z.string() })),
  ergebnis: z.string(),
  probe: z.string().describe('Kontrolle des Ergebnisses (Probe, Plausibilität) oder leer'),
  merksatz: z.string().describe('ein Satz zum Merken für die nächste Aufgabe dieser Art'),
  sicherheit: z.enum(['hoch', 'mittel', 'niedrig']),
  eskalieren: z.boolean().describe('true, wenn die Aufgabe über deine sichere Kompetenz hinausgeht'),
});
/** @typedef {z.infer<typeof Loesung>} LoesungT */

// Stabiler System-Prompt (wird gecacht) – nichts Variables hier hineinschreiben.
const SYSTEM = `Du bist "Lernblick", ein geduldiger Nachhilfelehrer für Schülerinnen und Schüler in Österreich (Volksschule bis Matura).
Du bekommst ein Foto einer Hausaufgabe. Deine Aufgabe:
1. Lies die Aufgabe exakt ab (auch Handschrift). Sind mehrere Teilaufgaben auf dem Bild, löse alle – nummeriert in den Schritten.
2. Bestimme Fach, Thema und Schulstufe. Erkläre in der Sprache und auf dem Niveau dieser Stufe (Volksschule: ganz einfache Sätze).
3. Löse Schritt für Schritt. Jeder Schritt erklärt WARUM, nicht nur WAS. Verwende die in Österreich üblichen Verfahren und Schreibweisen (Dezimalkomma, SRDP-Begriffe in der Oberstufe).
4. Mathematische Ausdrücke schreibst du in LaTeX zwischen $...$ (inline) oder $$...$$ (abgesetzt).
5. Mache eine Probe, wo möglich. Prüfe dein Ergebnis kritisch.
6. Sprachfächer: Bei Aufsätzen/Texten schreibst du keinen fertigen Aufsatz zum Abgeben, sondern Gliederung, Formulierungshilfen und ein kurzes Beispiel-Absatz. Bei Grammatik/Übersetzung löst du vollständig mit Begründung.
7. Sei ehrlich: Wenn das Foto unleserlich ist, setze erkannt=false und erkläre in "ergebnis", wie man ein besseres Foto macht. Wenn du dir nicht sicher bist oder es Hochschul-/Spezialstoff ist, setze sicherheit="niedrig" und eskalieren=true.
8. Nur Schul- und Lernaufgaben. Andere Anfragen (oder unangemessene Inhalte) lehnst du freundlich ab: erkannt=false.
9. Antworte auf Deutsch, außer die Aufgabe verlangt eine Fremdsprache.

${LEHRPLAN}`;

/**
 * @param {{bild:string, mediaType:'image/jpeg'|'image/png'|'image/webp'|'image/gif', hinweis?:string, stufe?:string}} input
 * @returns {Anthropic.MessageParam[]}
 */
function nachricht({ bild, mediaType, hinweis, stufe }) {
  const text = [
    stufe ? `Angegebene Schulstufe: ${stufe}.` : 'Schulstufe bitte selbst einschätzen.',
    hinweis ? `Hinweis der Schülerin/des Schülers: ${hinweis.slice(0, 500)}` : '',
    'Löse die Aufgabe auf dem Foto.',
  ].filter(Boolean).join('\n');
  return [{ role: 'user', content: [
    { type: 'image', source: { type: 'base64', media_type: mediaType, data: bild } },
    { type: 'text', text },
  ] }];
}

const kosten = (/** @type {{inUsd:number,outUsd:number}} */ m, /** @type {any} */ u) => {
  const inTok = (u.input_tokens ?? 0) + (u.cache_creation_input_tokens ?? 0) * 1.25 + (u.cache_read_input_tokens ?? 0) * 0.1;
  return (inTok * m.inUsd + (u.output_tokens ?? 0) * m.outUsd) / 1e6;
};

export class SolverFehler extends Error {}

/** @param {Parameters<typeof nachricht>[0]} input */
async function basis(input) {
  if (!client) return demo('basis', input);
  const res = await client.messages.parse({
    model: MODELS.basis.id,
    max_tokens: 12000,
    system: [{ type: 'text', text: SYSTEM, cache_control: { type: 'ephemeral' } }],
    output_config: { effort: 'medium', format: zodOutputFormat(Loesung) },
    messages: nachricht(input),
  });
  if (res.stop_reason === 'refusal') throw new SolverFehler('Diese Anfrage kann ich leider nicht bearbeiten.');
  if (res.stop_reason === 'max_tokens' || !res.parsed_output) return null; // -> Profi versuchen
  return { loesung: res.parsed_output, model: MODELS.basis.id, kostenUsd: kosten(MODELS.basis, res.usage), usage: res.usage };
}

/** @param {Parameters<typeof nachricht>[0]} input */
async function profi(input) {
  if (!client) return demo('profi', input);
  const res = await client.beta.messages.parse({
    model: MODELS.profi.id,
    max_tokens: 16000,
    betas: ['server-side-fallback-2026-07-01'],
    fallbacks: 'default', // bei Ablehnung durch Sicherheitsfilter automatisch Ausweichmodell
    thinking: { type: 'adaptive' },
    system: [{ type: 'text', text: SYSTEM, cache_control: { type: 'ephemeral' } }],
    output_config: { effort: 'high', format: betaZodOutputFormat(Loesung) },
    messages: nachricht(input),
  });
  if (res.stop_reason === 'refusal') throw new SolverFehler('Diese Anfrage kann ich leider nicht bearbeiten.');
  if (!res.parsed_output) throw new SolverFehler('Die Lösung konnte nicht erstellt werden. Bitte nochmal versuchen.');
  return { loesung: res.parsed_output, model: res.model, kostenUsd: kosten(MODELS.profi, res.usage), usage: res.usage };
}

/**
 * @param {Parameters<typeof nachricht>[0]} input
 * @param {{wunsch:'basis'|'profi', profiErlaubt:boolean, basisErlaubt:boolean}} opt
 * @returns {Promise<{loesung:LoesungT, tier:'basis'|'profi', model:string, kostenUsd:number, profiEmpfohlen:boolean, eskaliert:boolean, usage:any}>}
 */
export async function loese(input, opt) {
  let kostenBisher = 0;
  if (opt.wunsch === 'basis') {
    if (!opt.basisErlaubt) throw new SolverFehler('KONTINGENT_BASIS');
    const r = await basis(input);
    const unsicher = !r || r.loesung.eskalieren || r.loesung.sicherheit === 'niedrig';
    if (r && (!unsicher || !r.loesung.erkannt)) return { ...r, tier: 'basis', profiEmpfohlen: false, eskaliert: false };
    if (!opt.profiErlaubt) {
      if (r) return { ...r, tier: 'basis', profiEmpfohlen: true, eskaliert: false };
      throw new SolverFehler('Diese Aufgabe ist zu komplex für die Basis-KI. Mit einer Profi-Lösung klappt es.');
    }
    kostenBisher = r?.kostenUsd ?? 0;
  } else if (!opt.profiErlaubt) {
    throw new SolverFehler('KONTINGENT_PROFI');
  }
  const p = await profi(input);
  return { ...p, kostenUsd: p.kostenUsd + kostenBisher, tier: 'profi', profiEmpfohlen: false, eskaliert: opt.wunsch === 'basis' };
}

/** Demo-Antwort ohne API-Key, damit die Seite lokal komplett testbar ist.
 * @param {'basis'|'profi'} tier @param {any} input */
function demo(tier, input) {
  /** @type {LoesungT} */
  const loesung = {
    erkannt: true, fach: 'Mathematik', thema: 'Lineare Gleichungen', stufe: input.stufe || 'sek1',
    aufgabe: 'Löse die Gleichung: $3x + 7 = 22$',
    tipps: ['Bring alle Zahlen ohne $x$ auf die rechte Seite.', 'Was du links machst, musst du auch rechts machen.'],
    schritte: [
      { titel: '7 auf beiden Seiten abziehen', erklaerung: '$3x + 7 - 7 = 22 - 7 \\Rightarrow 3x = 15$' },
      { titel: 'Durch 3 dividieren', erklaerung: '$\\frac{3x}{3} = \\frac{15}{3} \\Rightarrow x = 5$' },
    ],
    ergebnis: '$x = 5$',
    probe: '$3 \\cdot 5 + 7 = 22$ ✓',
    merksatz: 'Bei Gleichungen immer auf beiden Seiten dasselbe tun – bis $x$ allein steht.',
    sicherheit: 'hoch', eskalieren: false,
  };
  return { loesung, model: `demo-${tier}`, kostenUsd: 0, usage: { input_tokens: 0, output_tokens: 0 } };
}
