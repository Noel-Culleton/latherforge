import type { Metadata } from 'next'
import Link from 'next/link'
import Nav from '@/components/Nav'
import Footer from '@/components/Footer'
import AppPreview from '@/components/AppPreview'

export const metadata: Metadata = {
  title: 'Get 3 Months Free — LatherForge Early Access',
  description: 'Be among the first to access LatherForge — the AI-powered business platform for handmade soap makers. Launching January 2027. The first 300 people who sign up by midnight on 26 December 2026 (Irish time) get 3 months of Craft Pack free. No card needed to join.',
  alternates: { canonical: 'https://latherforge.com/early-access/' }
}

export default function EarlyAccessPage() {
  return (
    <>
      <Nav />
      <style>{`
        .signup-layout { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 36px; align-items: start; }
        .signup-preview { min-width: 0; color: #7A6E62; }
        .app-preview { margin: 0; }
        @media (max-width: 860px) { .signup-layout { grid-template-columns: minmax(0, 1fr); } }
      `}</style>

      <main style={{ paddingTop: '68px' }}>
        {/* HERO */}
        <section style={{
          background: 'linear-gradient(160deg, #3E2820 0%, #5C3D2E 100%)',
          padding: '3rem 0', textAlign: 'center'
        }}>
          <div className="container">
            <div style={{
              display: 'inline-block',
              background: 'rgba(201,168,76,0.2)', border: '1px solid rgba(201,168,76,0.4)',
              color: '#E8C97A', fontSize: '0.75rem', fontWeight: 600,
              letterSpacing: '0.12em', textTransform: 'uppercase',
              padding: '0.4rem 1rem', marginBottom: '1.75rem'
            }}>
              Launching January 2027
            </div>
            <h1 style={{
              fontSize: 'clamp(2.5rem, 5vw, 4rem)',
              fontFamily: 'Cormorant Garamond, serif', fontWeight: 500,
              color: '#FAF7F2', lineHeight: 1.15, marginBottom: '1.25rem'
            }}>
              Keep your soap recipes, batches<br />
              <em style={{ color: '#C9A84C', fontStyle: 'italic' }}>and costs together</em>
            </h1>
            <p style={{ color: '#C9B49A', maxWidth: '500px', margin: '0 auto', fontSize: '1.05rem', lineHeight: 1.75, fontWeight: 300 }}>
              LatherForge helps soap makers manage recipes, track batches and know the cost of every bar. From recipe and batch records to labels, product photos and Shorts, LatherForge helps you make and present your soap in one place. Join now and we’ll email you when it opens on 1 January 2027.
            </p>
          </div>
        </section>

        {/* ZOHO FORM */}
        <section id="join" style={{ background: '#FAF7F2', padding: '5rem 0', scrollMarginTop: '90px' }}>
          <div className="container">
            <div className="signup-layout">
            <div style={{ minWidth: 0 }}>
              <div style={{ textAlign: 'center', marginBottom: '3rem' }}>
                <h2 style={{ fontSize: 'clamp(1.8rem, 4vw, 2.8rem)', color: '#3E2820', marginBottom: '0.75rem' }}>
                  Join LatherForge
                </h2>
                <p style={{ color: '#7A6E62', lineHeight: 1.7 }}>
                  Leave your details below to join the launch list. The first 300 people to sign up get 3 months of Craft Pack free, then €29/month to continue. The offer ends at midnight on 26 December 2026 (Irish time). No card needed to join.
                </p>
              </div>

              <div style={{
                background: '#FFFFFF', border: '1px solid #E8DFD0',
                padding: 'clamp(12px, 3vw, 40px)', boxShadow: '0 4px 24px rgba(92,61,46,0.06)'
              }}>
                <iframe
                  aria-label="LatherForge Early Access"
                  frameBorder="0"
                  style={{ height: '500px', width: '100%', border: 'none' }}
                  src="https://forms.zohopublic.eu/culletonnoelgm1/form/LatherForgeEarlyAccess/formperma/hNAOt2XHrbOxOMfDDaY8hViG7DnhJjJASyZ9UlZn3OM"
                />
              </div>

              <p style={{ textAlign: 'center', marginTop: '1.25rem', fontSize: '0.8rem', color: '#9A8878' }}>
                The first 300 people who sign up by midnight on 26 December 2026 (Irish time) get 3 months of Craft Pack free. No card needed to join. To continue after the founder period, choose Craft Pack (€29/month), Business Pack (€49/month) or Studio (€89/month) and add payment details. Nothing is charged unless you do.{' '}
                No spam. No selling your data. Just a single email when we launch.{' '}
                See our <Link href="/privacy/" style={{ color: '#7A6E62', textDecoration: 'underline' }}>privacy policy</Link>.
              </p>
            </div>
            <aside className="signup-preview">
              <h2 style={{ fontSize: '2rem', color: '#3E2820', marginBottom: '12px' }}>See what you are joining</h2>
              <p style={{ lineHeight: 1.7, marginBottom: '20px' }}>Build your formulas and see oil percentages, calculated amounts and recipe properties together.</p>
              <AppPreview />
            </aside>
            </div>
          </div>
        </section>
        {/* PERKS */}
        <section style={{ background: '#F0EAE0', padding: '4rem 0' }}>
          <div className="container">
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '1rem', textAlign: 'center' }}>
              {[
                { icon: '🎁', title: '3 Months Free', desc: 'On the Craft Pack, for the first 300 people who sign up by midnight on 26 December 2026 (Irish time). No card needed to join' },
                { icon: '💎', title: 'Monthly billing', desc: 'All plans are billed monthly. No yearly plans are available for now.' },
                { icon: '🚀', title: 'Early Access', desc: 'Get in before the public launch in January 2027' },
                { icon: '🗺️', title: 'Shape the Product', desc: 'Your feedback directly influences what we build next' }
              ].map((perk, i) => (
                <div key={i} style={{ background: '#FFFFFF', border: '1px solid #E8DFD0', padding: '1.75rem 1.25rem' }}>
                  <div style={{ fontSize: '1.75rem', marginBottom: '0.75rem' }}>{perk.icon}</div>
                  <h3 style={{ fontSize: '1.1rem', color: '#3E2820', marginBottom: '0.5rem' }}>{perk.title}</h3>
                  <p style={{ fontSize: '0.85rem', color: '#7A6E62', lineHeight: 1.6 }}>{perk.desc}</p>
                </div>
              ))}
            </div>
          </div>
        </section>

      </main>

      <Footer />
    </>
  )
}
