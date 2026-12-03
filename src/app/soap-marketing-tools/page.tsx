import type { Metadata } from 'next'
import Link from 'next/link'
import Image from 'next/image'
import Nav from '@/components/Nav'
import Footer from '@/components/Footer'

export const metadata: Metadata = {
  title: { absolute: 'Soap Marketing Tools: Labels, Promo Photos & Shorts | LatherForge' },
  description: 'Turn a soap recipe into a printable label, a mock-up on your own photo, styled promo photos and a 15-second Short, then post it to your socials. Your real soap, your brand, your shop link.',
  keywords: ['soap label maker', 'soap marketing', 'soap promo video', 'handmade soap social media', 'soap product photos', 'soap label template'],
  alternates: { canonical: 'https://latherforge.com/soap-marketing-tools/' },
  openGraph: {
    title: 'Soap Marketing Tools: from recipe to label to Short',
    description: 'Label, mock-up, promo photos and a 15-second Short of your own soap, posted from one place.',
    url: 'https://latherforge.com/soap-marketing-tools/'
  }
}

const STEPS = [
  ['1', 'Design your label', 'Start from the recipe you already saved. Name, scent and ingredients come across for you. Print on A4 or US Letter label sheets, or download a PDF.', 'Craft Pack'],
  ['2', 'Put it on your soap', 'Take a photo of your bar and LatherForge places the label on it, so you can see it before you print a whole sheet. No AI: just your photo and your label.', 'Craft Pack'],
  ['3', 'Styled promo photos', 'Lyla, the LatherForge assistant, builds a new background around your soap: a market table, flowers, a gift setting. Your soap stays your real photo.', 'Business Pack'],
  ['4', 'A 15-second Short', 'A vertical video for Reels, TikTok and YouTube Shorts: your soap, its name and scent, moving nature or soap-making scenes around it, optional words and soft nature sounds.', 'Business Pack'],
  ['5', 'Post it', 'Connect your own Facebook, Instagram, Threads, TikTok or YouTube accounts and post or schedule from LatherForge. Nothing goes out until you tick to say it is ready.', 'Business Pack']
] as const

const PROMISES = [
  ['Your real soap, always', 'The soap in every photo and Short is your own photo. AI only ever changes what is behind it.'],
  ['Your brand, not ours', 'Videos say "by" your brand. LatherForge only adds a small mark at the bottom.'],
  ['Your shop link', 'Captions point people to your Etsy shop or website. We never sell your soap for you.'],
  ['You say when it posts', 'Every post needs your tick before it goes out. You can schedule it or cancel it.'],
  ['Honest about AI', 'We tell you which parts are made with AI, and give you a line to add if your marketplace asks for one. Keep your main Etsy listing photo as your real, unedited photo.'],
  ['Careful wording', 'Words on videos are checked so they talk about scent, colour and lather, not skin or health claims.']
] as const

const FAQ = [
  ['Is the soap in the video made by AI?', 'No. The soap is always your own photo. The moving scenes around it come from the LatherForge clip library, which is made with AI, and the background of a styled photo is made by AI. You can also choose a Short with your photo only.'],
  ['Which plan do I need?', 'Craft Pack (€29 a month) includes labels and putting your label on a photo of your own soap, with no monthly marketing allowance or posting. Every maker gets the free starter pack once to make and download. Business Pack (€49 a month) and Studio (€89 a month) include monthly marketing allowances and posting to socials.'],
  ['Where does the music come from?', 'Shorts can use soft nature sounds such as birdsong, bees, a stream, rain or a fire. We only use recordings that their makers released free for any use, and we log where each one came from.'],
  ['How does posting work?', 'You connect your own accounts once. Posting is handled by Zernio, a posting service, which sends the post to the platforms you choose. Nothing goes out until you tick to say it is ready.'],
  ['When can I use it?', 'LatherForge opens on 1 January 2027. Join the early access list and we will email you when it opens.']
] as const

const faqSchema = {
  '@context': 'https://schema.org',
  '@type': 'FAQPage',
  mainEntity: FAQ.map(([q, a]) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: a } }))
}

const H2 = { fontSize: 'clamp(1.6rem, 3.5vw, 2.2rem)', color: '#3E2820', margin: '0 0 1rem' } as const
const CARD = { background: '#FFFFFF', border: '1px solid #E8DFD0', padding: '1.4rem' } as const
const BTN = { display: 'inline-block', background: '#5C3D2E', color: '#FAF7F2', padding: '0.85rem 1.4rem', fontWeight: 600, fontSize: '0.95rem', textDecoration: 'none' } as const
const TAG = (plan: string) => ({ display: 'inline-block', fontSize: '0.7rem', fontWeight: 600, letterSpacing: '0.08em', textTransform: 'uppercase' as const, padding: '0.2rem 0.55rem', marginTop: '0.75rem', background: plan === 'Craft Pack' ? '#EBF2EC' : '#F5EBD8', color: plan === 'Craft Pack' ? '#4F7353' : '#8A6A2E' })

// A drawn phone showing the layout of a Short (no real product photo, no AI image).
function PhoneMock() {
  return (
    <div aria-hidden="true" style={{ width: '230px', margin: '0 auto', background: '#1d140d', borderRadius: '28px', padding: '14px', boxShadow: '0 20px 50px rgba(62,40,32,0.25)' }}>
      <div style={{ position: 'relative', aspectRatio: '9 / 16', borderRadius: '18px', overflow: 'hidden', background: 'linear-gradient(170deg, #4b5d43 0%, #2c2a1f 55%, #1d140d 100%)', color: '#FAF7F2', textAlign: 'center' }}>
        <p style={{ fontSize: '0.55rem', letterSpacing: '0.18em', marginTop: '10%', color: '#C9A84C' }}>NEW SCENT</p>
        <p style={{ fontFamily: 'Cormorant Garamond, serif', fontSize: '1.35rem', fontWeight: 600, lineHeight: 1.1, margin: '4% 8% 0' }}>Lavender &amp; Oat</p>
        <p style={{ fontSize: '0.5rem', letterSpacing: '0.2em', marginTop: '3%', opacity: 0.85 }}>LAVENDER · OAT · HONEY</p>
        <div style={{ margin: '7% auto 0', width: '72%', aspectRatio: '4 / 5', background: '#EDE4D6', borderRadius: '10px', display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: '0 8px 20px rgba(0,0,0,0.35)' }}>
          <span style={{ fontSize: '0.6rem', color: '#7A6E62', padding: '0 12%' }}>Your real soap photo, with your label</span>
        </div>
        <span style={{ display: 'inline-block', marginTop: '6%', background: '#FBF6EE', color: '#2b1e14', fontSize: '0.55rem', fontWeight: 600, padding: '0.35rem 0.8rem', borderRadius: '999px' }}>Link in bio to order</span>
        <p style={{ fontFamily: 'Cormorant Garamond, serif', fontSize: '0.8rem', marginTop: '4%' }}>by Your Brand</p>
        <p style={{ position: 'absolute', bottom: '3%', left: 0, right: 0, fontSize: '0.45rem', opacity: 0.6 }}>Made with LatherForge</p>
      </div>
    </div>
  )
}

export default function SoapMarketingToolsPage() {
  return (
    <>
      <Nav />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(faqSchema) }} />
      <main style={{ paddingTop: '68px' }}>
        <section style={{ background: 'linear-gradient(160deg, #FAF7F2 0%, #EBF2EC 100%)', padding: '4rem 0 3rem' }}>
          <div className="container" style={{ maxWidth: '980px', display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))', gap: '2.5rem', alignItems: 'center' }}>
            <div>
              <nav style={{ fontSize: '0.8rem', color: '#9A8878', marginBottom: '1.5rem' }}>
                <Link href="/" style={{ color: '#9A8878' }}>Home</Link>
                <span style={{ margin: '0 0.5rem' }}>→</span>
                <span style={{ color: '#5C3D2E' }}>Marketing tools</span>
              </nav>
              <p style={{ fontSize: '0.75rem', fontWeight: 600, letterSpacing: '0.1em', textTransform: 'uppercase', color: '#7A9E7E', marginBottom: '0.6rem' }}>Marketing tools</p>
              <h1 style={{ fontSize: 'clamp(2rem, 5vw, 3rem)', color: '#3E2820', marginBottom: '1rem', lineHeight: 1.15 }}>
                From your recipe to your next product post
              </h1>
              <p style={{ color: '#3E2820', lineHeight: 1.6, fontSize: '1.08rem', marginBottom: '1.5rem' }}>
                You already did the hard part: you made the soap. LatherForge turns the recipe you saved into a label, a mock-up on your own photo, styled promo photos and a 15-second video, then posts it to your socials. One place, no design app, no editing app.
              </p>
              <Link href="/early-access#join" style={BTN}>Get early access</Link>
              <p style={{ fontSize: '0.8rem', color: '#7A6E62', marginTop: '0.75rem' }}>Opens 1 January 2027. The first 300 people who sign up by midnight on 26 December 2026 (Irish time) get 3 months of Craft Pack free.</p>
            </div>
            <PhoneMock />
          </div>
        </section>

        <section style={{ background: '#FAF7F2', padding: '3.5rem 0 0' }}>
          <div className="container" style={{ maxWidth: '980px' }}>
            <h2 style={H2}>A real look inside</h2>
            <figure style={{ margin: 0 }}>
              <a href="/images/latherforge-marketing-hub.jpg" target="_blank" rel="noopener noreferrer" aria-label="View the full-size LatherForge Marketing screen (opens in a new tab)">
                <Image src="/images/latherforge-marketing-hub.jpg" width={1462} height={700} alt="The LatherForge Marketing screen: six steps from designing a label to posting to your socials, with your social accounts below." sizes="(max-width: 1000px) 100vw, 980px" style={{ display: 'block', width: '100%', height: 'auto', borderRadius: '12px', border: '1px solid #E8DFD0', boxShadow: '0 12px 30px rgba(62,40,32,0.12)' }} />
              </a>
              <figcaption style={{ fontSize: '0.85rem', color: '#7A6E62', lineHeight: 1.6, marginTop: '0.75rem' }}>
                The Marketing screen in LatherForge, ahead of launch. Tap the image to enlarge.
              </figcaption>
            </figure>
          </div>
        </section>

        <section style={{ background: '#FAF7F2', padding: '3.5rem 0' }}>
          <div className="container" style={{ maxWidth: '980px' }}>
            <h2 style={H2}>How it works</h2>
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(260px, 1fr))', gap: '1rem' }}>
              {STEPS.map(([n, t, d, plan]) => (
                <div key={n} style={CARD}>
                  <p style={{ fontFamily: 'Cormorant Garamond, serif', fontSize: '2rem', color: '#C9A84C', lineHeight: 1 }}>{n}</p>
                  <p style={{ fontWeight: 600, color: '#3E2820', margin: '0.4rem 0' }}>{t}</p>
                  <p style={{ fontSize: '0.9rem', color: '#5C4A3A', lineHeight: 1.6 }}>{d}</p>
                  <span style={TAG(plan)}>{plan}</span>
                </div>
              ))}
            </div>
          </div>
        </section>

        <section style={{ background: '#F0EAE0', padding: '3.5rem 0' }}>
          <div className="container" style={{ maxWidth: '980px' }}>
            <h2 style={H2}>Our promises to you</h2>
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(260px, 1fr))', gap: '1rem' }}>
              {PROMISES.map(([t, d]) => (
                <div key={t} style={CARD}>
                  <p style={{ fontWeight: 600, color: '#3E2820', marginBottom: '0.35rem' }}>{t}</p>
                  <p style={{ fontSize: '0.9rem', color: '#5C4A3A', lineHeight: 1.6 }}>{d}</p>
                </div>
              ))}
            </div>
          </div>
        </section>

        <section style={{ background: '#FAF7F2', padding: '3.5rem 0' }}>
          <div className="container" style={{ maxWidth: '860px' }}>
            <h2 style={H2}>Which plan has what</h2>
            <div style={{ overflowX: 'auto' }}>
              <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: '0.9rem', color: '#3E2820', background: '#FFFFFF' }}>
                <thead>
                  <tr style={{ background: '#5C3D2E', color: '#FAF7F2', textAlign: 'left' }}>
                    <th style={{ padding: '0.7rem' }}></th>
                    <th style={{ padding: '0.7rem' }}>Craft Pack €29</th>
                    <th style={{ padding: '0.7rem' }}>Business Pack €49</th>
                    <th style={{ padding: '0.7rem' }}>Studio €89</th>
                  </tr>
                </thead>
                <tbody>
                  {[
                    ['Label designer, print sheets and PDF', 'Yes', 'Yes', 'Yes'],
                    ['Label on your own soap photo', 'Yes', 'Yes', 'Yes'],
                    ['Styled photo requests each month (3 photos + 2 redos each)', '—', '10', '30'],
                    ['Promo Shorts each month', '—', '10', '30'],
                    ['Video-line requests each month', '—', '60', '180'],
                    ['Post and schedule to your socials', '—', 'Yes', 'Yes']
                  ].map(row => (
                    <tr key={row[0]} style={{ borderBottom: '1px solid #E8DFD0' }}>
                      {row.map((c, i) => <td key={i} style={{ padding: '0.65rem 0.7rem', fontWeight: i === 0 ? 500 : 400 }}>{c}</td>)}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
            <p style={{ fontSize: '0.82rem', color: '#7A6E62', marginTop: '0.75rem' }}>All plans are billed monthly. No yearly plans are available for now. Every maker gets 5 Shorts, 5 styled photo requests and 10 video-line requests, once, to make and download. Use them any time while your account is active. Posting needs Business Pack or Studio. A €20 top-up adds 10 Shorts, 10 styled photo requests and 60 video-line requests; paid members and founders during their free 3 months can buy them.</p>

            <h2 style={{ ...H2, marginTop: '3rem' }}>Questions</h2>
            {FAQ.map(([q, a]) => (
              <div key={q} style={{ marginBottom: '1.25rem' }}>
                <p style={{ fontWeight: 600, color: '#3E2820', marginBottom: '0.3rem' }}>{q}</p>
                <p style={{ fontSize: '0.92rem', color: '#5C4A3A', lineHeight: 1.7 }}>{a}</p>
              </div>
            ))}

            <div style={{ ...CARD, marginTop: '2.5rem', textAlign: 'center' }}>
              <h2 style={{ fontSize: '1.5rem', color: '#3E2820', marginBottom: '0.5rem' }}>Be first in when it opens</h2>
              <p style={{ fontSize: '0.92rem', color: '#5C4A3A', lineHeight: 1.7, marginBottom: '1.25rem' }}>
                Leave your details and we&apos;ll email you on launch day. The first 300 people who sign up by midnight on 26 December 2026 (Irish time) get 3 months free on the Craft Pack, with no card needed to start.
              </p>
              <Link href="/early-access#join" style={BTN}>Get early access</Link>
            </div>

            <p style={{ fontSize: '0.78rem', color: '#7A6E62', lineHeight: 1.7, marginTop: '2rem' }}>
              The phone picture on this page is a drawing of the layout, not a real product photo. You are responsible for what you post and for following each platform&apos;s and marketplace&apos;s rules, including any rules about AI-edited images.
            </p>
          </div>
        </section>
      </main>
      <Footer />
    </>
  )
}
