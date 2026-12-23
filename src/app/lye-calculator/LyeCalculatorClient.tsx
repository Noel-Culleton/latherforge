'use client'
import { useEffect, useRef, useState } from 'react'
import { track } from '@vercel/analytics'
import { OILS, calculateLye, type OilEntry } from '@/lib/soap'
import type { LyeType, Method } from '@/lib/soap'

// Built on the server from reviewed recipes only (see page.tsx). This component must
// not import '@/lib/recipes', or every draft recipe would ship to the browser.
// The 3-months-free offer is for the first 300 people who sign up by midnight on 26 December 2026 (Irish time) (keep in step with
// src/app/early-access/page.tsx and src/components/WaitlistSignup.tsx).
const EARLY_OFFER_ENDS = Date.UTC(2026, 11, 27) // End of 26 Dec 2026 (Irish time); December uses UTC

export type RecipePreset = { slug: string; lyeType: LyeType; method: Method; superfat: number; oils: OilEntry[] }

export default function LyeCalculatorClient({ presets }: { presets: RecipePreset[] }) {
  const [lyeType, setLyeType] = useState<'NaOH' | 'KOH'>('NaOH')
  const [method, setMethod] = useState<'cold' | 'hot'>('cold')
  const [superfat, setSuperfat] = useState(5)
  const [unit, setUnit] = useState<'g' | 'oz'>('g')
  const [oils, setOils] = useState<OilEntry[]>([{ oil: 'Olive Oil', weight: '' }, { oil: 'Coconut Oil (76°)', weight: '' }])
  const [results, setResults] = useState<{ lye: number; water: number; totalOil: number } | null>(null)
  const [error, setError] = useState('')
  const resultsRef = useRef<HTMLDivElement>(null)
  const earlyOfferOpen = Date.now() < EARLY_OFFER_ENDS

  // Prefill from a recipe page link: /lye-calculator/?recipe=<slug>
  useEffect(() => {
    const slug = new URLSearchParams(window.location.search).get('recipe') || ''
    const recipe = presets.find(p => p.slug === slug)
    if (!recipe) return
    setLyeType(recipe.lyeType); setMethod(recipe.method); setSuperfat(recipe.superfat)
    setOils(recipe.oils); setResults(calculateLye(recipe.oils, recipe.lyeType, recipe.superfat))
  }, [presets])

  const addOil = () => setOils([...oils, { oil: 'Olive Oil', weight: '' }])
  const removeOil = (i: number) => setOils(oils.filter((_, idx) => idx !== i))
  const updateOil = (i: number, field: keyof OilEntry, val: string) => {
    const updated = [...oils]
    updated[i] = { ...updated[i], [field]: val }
    setOils(updated)
  }

  const calculate = () => {
    setError('')
    const r = calculateLye(oils, lyeType, superfat)
    if (!r) { setError('Please enter at least one oil weight.'); return }
    setResults(r)
    track('lye_calculated')
    // On phones the result sits below the form, so bring it (and the sign-up box) into view.
    if (window.innerWidth <= 640) setTimeout(() => resultsRef.current?.scrollIntoView({ behavior: 'smooth', block: 'start' }), 50)
  }

  const reset = () => { setOils([{ oil: 'Olive Oil', weight: '' }, { oil: 'Coconut Oil (76°)', weight: '' }]); setResults(null); setError('') }

  const inputStyle = {
    width: '100%', padding: '0.65rem 0.85rem',
    border: '1px solid #D4C8BB', background: '#FAF7F2',
    fontFamily: 'Jost, sans-serif', fontSize: '0.9rem', color: '#3E2820',
    outline: 'none'
  }

  const selectStyle = { ...inputStyle, cursor: 'pointer' }

  return (
    <section style={{ background: '#FAF7F2', padding: '4rem 0' }}>
      <div className="container" style={{ maxWidth: '800px' }}>
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '3rem' }}>

          {/* LEFT — INPUTS */}
          <div>
            {/* Lye Type */}
            <div style={{ marginBottom: '1.75rem' }}>
              <label style={{ display: 'block', fontSize: '0.75rem', fontWeight: 600, letterSpacing: '0.08em', textTransform: 'uppercase', color: '#5C3D2E', marginBottom: '0.6rem' }}>Lye Type</label>
              <div style={{ display: 'flex', gap: '0.75rem' }}>
                {(['NaOH', 'KOH'] as const).map(t => (
                  <button key={t} onClick={() => setLyeType(t)} style={{
                    flex: 1, padding: '0.7rem',
                    background: lyeType === t ? '#5C3D2E' : '#FFFFFF',
                    color: lyeType === t ? '#F5EDD6' : '#5C3D2E',
                    border: `1px solid ${lyeType === t ? '#5C3D2E' : '#D4C8BB'}`,
                    fontFamily: 'Jost, sans-serif', fontWeight: 500, fontSize: '0.9rem', cursor: 'pointer'
                  }}>
                    {t} {t === 'NaOH' ? '(Bar Soap)' : '(Liquid Soap)'}
                  </button>
                ))}
              </div>
            </div>

            {/* Method */}
            <div style={{ marginBottom: '1.75rem' }}>
              <label style={{ display: 'block', fontSize: '0.75rem', fontWeight: 600, letterSpacing: '0.08em', textTransform: 'uppercase', color: '#5C3D2E', marginBottom: '0.6rem' }}>Method</label>
              <div style={{ display: 'flex', gap: '0.75rem' }}>
                {(['cold', 'hot'] as const).map(m => (
                  <button key={m} onClick={() => setMethod(m)} style={{
                    flex: 1, padding: '0.7rem',
                    background: method === m ? '#5C3D2E' : '#FFFFFF',
                    color: method === m ? '#F5EDD6' : '#5C3D2E',
                    border: `1px solid ${method === m ? '#5C3D2E' : '#D4C8BB'}`,
                    fontFamily: 'Jost, sans-serif', fontWeight: 500, fontSize: '0.9rem', cursor: 'pointer'
                  }}>
                    {m === 'cold' ? 'Cold Process' : 'Hot Process'}
                  </button>
                ))}
              </div>
            </div>

            {/* Units — the maths is unit-agnostic, so this only changes labels */}
            <div style={{ marginBottom: '1.75rem' }}>
              <label style={{ display: 'block', fontSize: '0.75rem', fontWeight: 600, letterSpacing: '0.08em', textTransform: 'uppercase', color: '#5C3D2E', marginBottom: '0.6rem' }}>Units</label>
              <div style={{ display: 'flex', gap: '0.75rem' }}>
                {(['g', 'oz'] as const).map(u => (
                  <button key={u} onClick={() => setUnit(u)} style={{
                    flex: 1, padding: '0.7rem',
                    background: unit === u ? '#5C3D2E' : '#FFFFFF',
                    color: unit === u ? '#F5EDD6' : '#5C3D2E',
                    border: `1px solid ${unit === u ? '#5C3D2E' : '#D4C8BB'}`,
                    fontFamily: 'Jost, sans-serif', fontWeight: 500, fontSize: '0.9rem', cursor: 'pointer'
                  }}>
                    {u === 'g' ? 'Grams' : 'Ounces'}
                  </button>
                ))}
              </div>
            </div>

            {/* Superfat */}
            <div style={{ marginBottom: '1.75rem' }}>
              <label style={{ display: 'block', fontSize: '0.75rem', fontWeight: 600, letterSpacing: '0.08em', textTransform: 'uppercase', color: '#5C3D2E', marginBottom: '0.6rem' }}>
                Superfat: {superfat}%
              </label>
              <input type="range" min="0" max="20" step="1" value={superfat}
                onChange={e => setSuperfat(Number(e.target.value))}
                style={{ width: '100%', accentColor: '#C9A84C', cursor: 'pointer' }}
              />
              <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.75rem', color: '#9A8878', marginTop: '0.3rem' }}>
                <span>0% (Full Cleanse)</span><span>5% (Standard)</span><span>20% (Super Mild)</span>
              </div>
            </div>

            {/* Oils */}
            <div style={{ marginBottom: '1.5rem' }}>
              <label style={{ display: 'block', fontSize: '0.75rem', fontWeight: 600, letterSpacing: '0.08em', textTransform: 'uppercase', color: '#5C3D2E', marginBottom: '0.75rem' }}>
                Oils & Butters ({unit === 'g' ? 'grams' : 'ounces'})
              </label>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.6rem' }}>
                {oils.map((o, i) => (
                  <div key={i} style={{ display: 'flex', gap: '0.5rem', alignItems: 'center' }}>
                    <select value={o.oil} onChange={e => updateOil(i, 'oil', e.target.value)} style={{ ...selectStyle, flex: 2 }}>
                      {Object.keys(OILS).map(name => <option key={name}>{name}</option>)}
                    </select>
                    <input type="number" placeholder={unit} value={o.weight}
                      onChange={e => updateOil(i, 'weight', e.target.value)}
                      style={{ ...inputStyle, flex: 1, textAlign: 'center' }}
                      min="0"
                    />
                    {oils.length > 1 && (
                      <button onClick={() => removeOil(i)} style={{ background: 'none', border: 'none', color: '#9A8878', cursor: 'pointer', fontSize: '1.1rem', lineHeight: 1 }}>×</button>
                    )}
                  </div>
                ))}
              </div>
              <button onClick={addOil} style={{
                marginTop: '0.75rem', background: 'none', border: '1px dashed #C9A84C',
                color: '#8B6010', fontFamily: 'Jost, sans-serif', fontSize: '0.8rem',
                fontWeight: 500, padding: '0.5rem 1rem', cursor: 'pointer', width: '100%'
              }}>
                + Add Another Oil
              </button>
            </div>

            {error && <p style={{ color: '#C0392B', fontSize: '0.85rem', marginBottom: '1rem' }}>{error}</p>}

            <div style={{ display: 'flex', gap: '0.75rem' }}>
              <button onClick={calculate} className="btn-primary" style={{ flex: 1 }}>
                Calculate Lye
              </button>
              <button onClick={reset} className="btn-outline" style={{ flex: 1 }}>
                Reset
              </button>
            </div>
          </div>

          {/* RIGHT — RESULTS */}
          <div ref={resultsRef}>
            <div style={{
              background: results ? '#3E2820' : '#F0EAE0',
              border: `1px solid ${results ? '#3E2820' : '#E8DFD0'}`,
              padding: '2rem', minHeight: '400px',
              display: 'flex', flexDirection: 'column', justifyContent: 'center'
            }}>
              {results ? (
                <>
                  <p style={{ fontSize: '0.75rem', fontWeight: 600, letterSpacing: '0.1em', textTransform: 'uppercase', color: '#C9A84C', marginBottom: '1.5rem' }}>
                    Your Recipe
                  </p>

                  {[
                    { label: `${lyeType} Required`, value: `${results.lye} ${unit}`, highlight: true },
                    { label: 'Water Required', value: `${results.water} ${unit}`, highlight: false },
                    { label: 'Total Oil Weight', value: `${results.totalOil} ${unit}`, highlight: false },
                    { label: 'Superfat', value: `${superfat}%`, highlight: false },
                    { label: 'Method', value: method === 'cold' ? 'Cold Process' : 'Hot Process', highlight: false }
                  ].map((row, i) => (
                    <div key={i} style={{
                      display: 'flex', justifyContent: 'space-between', alignItems: 'center',
                      padding: '0.85rem 0',
                      borderBottom: i < 4 ? '1px solid rgba(255,255,255,0.08)' : 'none'
                    }}>
                      <span style={{ fontSize: '0.85rem', color: '#A89882' }}>{row.label}</span>
                      <span style={{
                        fontSize: row.highlight ? '1.6rem' : '1rem',
                        fontFamily: row.highlight ? 'Cormorant Garamond, serif' : 'Jost, sans-serif',
                        fontWeight: row.highlight ? 500 : 600,
                        color: row.highlight ? '#C9A84C' : '#FAF7F2'
                      }}>
                        {row.value}
                      </span>
                    </div>
                  ))}

                  <div style={{ marginTop: '1.75rem', background: 'rgba(201,168,76,0.1)', border: '1px solid rgba(201,168,76,0.2)', padding: '1rem' }}>
                    <p style={{ fontSize: '0.8rem', color: '#C9A84C', fontWeight: 600, marginBottom: '0.3rem' }}>⚠️ Safety Reminder</p>
                    <p style={{ fontSize: '0.78rem', color: '#A89882', lineHeight: 1.6 }}>
                      Check the lye and water against a second source before you mix. Always add lye to water — never water to lye. Wear gloves and eye protection. Work in a ventilated area.
                    </p>
                  </div>
                </>
              ) : (
                <div style={{ textAlign: 'center' }}>
                  <div style={{ fontSize: '3rem', marginBottom: '1rem' }}>⚗️</div>
                  <p style={{ fontFamily: 'Cormorant Garamond, serif', fontSize: '1.5rem', color: '#7A6E62', marginBottom: '0.5rem' }}>
                    Ready to Calculate
                  </p>
                  <p style={{ fontSize: '0.85rem', color: '#9A8878', lineHeight: 1.6 }}>
                    Add your oils and weights on the left, then click Calculate Lye.
                  </p>
                </div>
              )}
            </div>

            {results && (
              <div style={{ marginTop: '1.5rem', background: '#EBF2EC', border: '1px solid #C5D8C7', padding: '1.25rem' }}>
                <p style={{ fontSize: '0.95rem', fontWeight: 600, color: '#3E2820', marginBottom: '0.4rem' }}>
                  Your lye is calculated. Want to save this recipe?
                </p>
                <p style={{ fontSize: '0.85rem', color: '#5C7A5E', lineHeight: 1.6, marginBottom: '0.75rem' }}>
                  LatherForge keeps your recipes, batches and cost per bar in one place. Launching January 2027.{' '}
                  {earlyOfferOpen
                    ? <strong style={{ color: '#3E2820' }}>The first 300 people who sign up by midnight on 26 December 2026 (Irish time) get 3 months free on the Craft Pack. No card needed.</strong>
                    : <strong style={{ color: '#3E2820' }}>The founder offer closed on 26 December. New members get a 14-day free trial.</strong>}
                </p>
                <a href="/early-access/" onClick={() => track('calc_result_signup_click')} style={{
                  display: 'block', textAlign: 'center', background: '#5C3D2E',
                  color: '#F5EDD6', fontFamily: 'Jost, sans-serif', fontWeight: 600,
                  fontSize: '0.85rem', letterSpacing: '0.06em', textTransform: 'uppercase',
                  padding: '0.8rem', textDecoration: 'none'
                }}>
                  {earlyOfferOpen ? 'Get 3 months free' : 'Get early access'}
                </a>
              </div>
            )}
          </div>
        </div>
      </div>

      <style>{`
        @media (max-width: 640px) {
          .container > div { grid-template-columns: 1fr !important; }
        }
      `}</style>
    </section>
  )
}
