import { getReviewedRecipes } from './recipes'

// Automatic internal links for article text.
// The first mention of each topic on a page links to that topic's own page.
// Each target is linked at most once per page, and a page never links to itself.

export type LinkRule = { href: string; pattern: RegExp }
export type Segment = { text: string; href?: string }

const rule = (href: string, terms: string[]): LinkRule => ({
  href,
  // Longest terms first so "cosmetic product safety report" wins over shorter overlaps.
  pattern: new RegExp(`\\b(?:${[...terms].sort((a, b) => b.length - a.length).map(t => t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|')})\\b`, 'i')
})

const BASE_RULES: LinkRule[] = [
  rule('/blog/soap-moulds-cutters-cutting-boards/', ['soap cutting boards', 'soap cutters', 'soap moulds', 'soap molds']),
  rule('/cpsr-for-soap/', ['CPSR', 'Cosmetic Product Safety Report', 'safety assessment']),
  rule('/sap-values/', ['SAP values', 'SAP value', 'saponification values', 'saponification value']),
  rule('/lye-calculator/', ['lye calculator', 'soap calculator']),
  rule('/etsy-pricing-calculator/', ['Etsy fees', 'Etsy fee', 'Etsy pricing']),
  rule('/blog/what-is-lye/', ['what is lye', 'lye soap', 'lye safety', 'sodium hydroxide', 'caustic soda']),
  rule('/blog/how-to-make-goat-milk-soap/', ['goat milk soaps', 'goat milk soap', 'milk soaps', 'milk soap', 'goat milk']),
  rule('/blog/tallow-soap/', ['tallow soap', 'beef tallow', 'tallow']),
  rule('/blog/how-long-does-soap-need-to-cure/', ['cure times', 'cure time', 'curing time', 'curing', 'cure']),
  rule('/blog/how-to-make-hot-process-soap/', ['hot process soap', 'hot process']),
  rule('/blog/how-to-make-liquid-soap/', ['liquid soap']),
  rule('/blog/cold-process-soap-beginners-guide/', ['cold process soap']),
  rule('/blog/cold-process-soap-problems/', ['soap problems', 'soda ash', 'seized soap', 'glycerin rivers']),
  rule('/blog/soap-making-tools/', ['soap making tools', 'soap making equipment', 'safety goggles', 'goggles', 'digital scale']),
  rule('/blog/best-stick-blenders-for-soap-making/', ['stick blenders', 'stick blender', 'immersion blender']),
  rule('/blog/best-oils-for-soap-making/', ['oils for soap making', 'soap making oils', 'best oils', 'base oils', 'carrier oils', 'coconut oil', 'olive oil']),
  rule('/blog/best-essential-oils-for-soap/', ['essential oils for soap', 'essential oils', 'essential oil', 'fragrance oils', 'fragrance oil']),
  rule('/blog/best-soap-making-kits-for-beginners/', ['soap making kits', 'soap making kit', 'melt and pour']),
  rule('/blog/best-candle-making-kits-for-beginners/', ['candle making kits', 'candle making kit', 'candle making']),
  rule('/free-soap-journal/', ['batch records', 'batch record', 'soap journal', 'batch journal']),
  rule('/blog/selling-handmade-soap-legal-requirements/', ['sell soap legally', 'selling soap legally', 'selling handmade soap legally']),
  rule('/blog/lye-calculator-guide/', ['how to use a lye calculator', 'superfat percentage', 'superfatting', 'superfat']),
  rule('/blog/etsy-soap-shop-tips/', ['Etsy soap shop', 'Etsy shop', 'Etsy shops', 'selling on Etsy', 'sell on Etsy', 'Etsy']),
  rule('/blog/what-is-lather-in-soap/', ['bubbly lather', 'creamy lather', 'lather']),
  rule('/blog/what-is-a-salt-bar/', ['salt bars', 'salt bar', 'salt soap']),
  rule('/blog/gel-phase-soap/', ['gel phase', 'gelled soap', 'gelling', 'gelled', 'insulating', 'insulate', 'insulation']),
  rule('/blog/soap-gift-sets/', ['soap gift sets', 'soap gift set', 'soap gifts', 'gift sets', 'gift set']),
  rule('/blog/where-to-buy-lye/', ['where to buy lye', 'where to buy caustic soda', 'buy lye', 'buying lye']),
  rule('/blog/soap-making-supplies-australia/', ['soap making supplies in Australia', 'Australian', 'Australia']),
  rule('/blog/soap-making-supplies-nz/', ['soap making supplies in New Zealand', 'New Zealand', 'NZ']),
  rule('/blog/selling-soap-in-canada/', ['selling soap in Canada', 'Canadian', 'Canada'])
]

export function getLinkRules(): LinkRule[] {
  const rules = [...BASE_RULES]
  if (getReviewedRecipes().length > 0) rules.push(rule('/soap-recipes/', ['soap recipes']))
  return rules
}

const norm = (p: string) => (p.endsWith('/') ? p : `${p}/`)

/**
 * Split text into plain and linked segments.
 * `used` is shared across a whole page so each target is linked once.
 */
export function autolink(text: string, used: Set<string>, currentPath: string, rules: LinkRule[] = getLinkRules()): Segment[] {
  const self = norm(currentPath)
  const out: Segment[] = []
  let rest = text
  for (;;) {
    let best: { index: number; length: number; href: string } | null = null
    for (const r of rules) {
      if (used.has(r.href) || norm(r.href) === self) continue
      const m = r.pattern.exec(rest)
      if (m && (best === null || m.index < best.index)) best = { index: m.index, length: m[0].length, href: r.href }
    }
    if (!best) break
    if (best.index > 0) out.push({ text: rest.slice(0, best.index) })
    out.push({ text: rest.slice(best.index, best.index + best.length), href: best.href })
    used.add(best.href)
    rest = rest.slice(best.index + best.length)
  }
  if (rest) out.push({ text: rest })
  return out
}
