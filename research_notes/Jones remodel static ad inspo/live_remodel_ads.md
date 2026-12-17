# Live remodel / contractor static ad inspiration (Meta) for Jones Contracting, Ad 2 collage

Method and limits (read first):
- Atria library search: the workspace has used up its monthly ad-search allowance (error 42901), and Atria rate limits ("Too Many Requests") blocked most advertiser-scoped calls. The two advertiser-scoped pulls that worked (Dream Home Remodeling, THYNK Remodeling) returned only off-topic gutter/siding statics from 2024 and talking-head videos from 2026, so none of them made the shortlist.
- The Meta Ad Library tool (ads_library_search, US) did return real ads. Each one has an advertiser, a link title, a delivery start date and a snapshot link. The tool does NOT return the image, body copy or CTA. facebook.com/ads/library returned HTTP 403 to WebFetch, so I could not open any creative to check its layout, headline or CTA.
- All delivery start dates below are converted from the Unix timestamps the API returned (UTC, about ±1 day). Every candidate started between late November and mid-December 2026, so **none has a long run, and run time can't be used as a performance signal for any of them.**
- Where a "format" is given, I inferred it from the link title (for example, pipe-separated titles like "A | B | C" are the multi-card/carousel pattern, and "Swipe to see..." means a carousel). I have not confirmed any of these visually.

## Which remodel/contractor advertisers run long-lived static collage or before/after ads?

### Takeaway
I couldn't answer this with verified data this session. Atria, which has the run-length data, was out of searches. The Meta tool only surfaced ads launched in the last ~3 weeks. Someone needs to open the snapshot links below by hand and check "Started running on" for the advertisers' older ads.

### Cited Findings
- Lamont Bros. Design & Construction, "Transform Your Home with Lamont Bros." Active, delivery started about 2026-11-25. This is the oldest active hit for "whole home remodel" (about 3 weeks). — [Meta Ad Library](https://www.facebook.com/ads/library/?id=1125978290422664)
- JJS Construction & Remodeling LLC, link-title card sequence "Before | Demo Day | Taking Shape | After | Free estimates". This is a before/during/after progression, probably a carousel or multi-image. Started about 2026-12-07. — [Meta Ad Library](https://www.facebook.com/ads/library/?id=1713861236745009)
- Cactus Kitchen & Bath, cards "Dark Cabinets + Quartz Island | All-White, Waterfall Island | Open Concept, Black Cabinets | Warm Wood + White Quartz | From Dated Oak to White + Navy". A project-portfolio sequence whose last card is a before/after. Started about 2026-12-11. — [Meta Ad Library](https://www.facebook.com/ads/library/?id=1580201254128335)
- Creekside Pro Construction, cards "Open kitchen with island | Waterfall marble island | Wood tone cabinets | New living space | Primary bathroom | Another happy homeowner". Started about 2026-12-14. — [Meta Ad Library](https://www.facebook.com/ads/library/?id=1153915614279084)
- Dream Home Remodeling (205 lifetime ads in Atria): its longest-running image ads were gutter/siding cost-curiosity statics. The longest ran 78 days (2024-01-30 to 2024-04-18), titled "Prices May Surprise You (Hurry Up)". This is the only longevity data point I got. It is off-topic and dated. — [Atria advertiser pull, ad m369755199130644, preview](https://cdn.tryatria.com/adfiles/m369755199130644_xyQ6KQocMHE.jpeg)
- Atria lists these remodel advertisers with Meta history, as candidates for a manual check: Mad City Windows & Baths (341 ads, data as of 2026-12-17), Upgrade Remodeling LLC (134), DFW Improved (34, as of 2026-12-16), Greenline Remodeling (33), Thynk Remodeling (31, as of 2026-12-16). — Atria inspo_advertiser_search (internal tool, no public URL)

### Inferences
- Pipe-separated link titles like JJS, Cactus and Creekside are typical of multi-card ads. They suggest that local remodelers do sell remodels as project photo sequences (a collage-like story), but none of these is confirmed to be a single 4:5 collage.

### Gaps
- Run lengths beyond about 3 weeks for any remodel static. I need Atria (allowance resets next month) or a manual Ad Library check.
- Visual confirmation of layout, headline text on the image, and CTA for every ad listed.

## Which ads specifically sell open concept / wall removal / layout change?

### Takeaway
Seven real, currently active US ads (all started Dec 2026) talk directly about wall removal, open concept, layout or whole-home renovation in their headline. KLM LLC's "Swipe to See This Wall-Removal Remodel" and Creekside's "Open Concept Kitchen Remodel" match Jones Ad 2 most closely.

### Cited Findings
1. **KLM LLC**, headline "Swipe to See This Wall-Removal Remodel". Probably a carousel (inferred from "Swipe"). Started about 2026-12-16. This is the most direct match to the Ad 2 topic. — [Meta Ad Library](https://www.facebook.com/ads/library/?id=4490501271260585)
2. **Creekside Pro Construction**, headline "Open Concept Kitchen Remodel" (two ad IDs, so likely an A/B pair). Started about 2026-12-15. — [Ad 1](https://www.facebook.com/ads/library/?id=1887040796044225), [Ad 2](https://www.facebook.com/ads/library/?id=1673726754244734)
3. **A & E Construction LLC**, headline "Whole-Home Renovation? Free Walkthrough". Question headline plus a low-friction offer. Started about 2026-12-11. — [Meta Ad Library](https://www.facebook.com/ads/library/?id=2376701403114657)
4. **HD Remodel**, headline "Full home remodeling starts at just $59,997". Price anchor on a full-home remodel. Started about 2026-12-14. — [Meta Ad Library](https://www.facebook.com/ads/library/?id=1985599565749497)
5. **JT Home Building** (Denver), headline "Whole-Home Remodeling in Denver". City-named service headline. Started about 2026-12-17. — [Meta Ad Library](https://www.facebook.com/ads/library/?id=1165260979586915)
6. **Elite Team Builders Inc.**, headlines "Compare Kitchen Layouts" / "Plan Your Kitchen Remodel", cards including "Layout & Work Zones". This is layout as the selling point. Several variants started about 2026-12-17. — [Compare Kitchen Layouts](https://www.facebook.com/ads/library/?id=2241632053120969), [Plan Your Kitchen Remodel](https://www.facebook.com/ads/library/?id=1510206261178680)
7. **Best Priced Handyman**, cards including "Open Concept Shower | Open Floor Plan". Started about 2026-12-14. — [Meta Ad Library](https://www.facebook.com/ads/library/?id=1712565990301962)
8. **No Limit Construction Inc.**, headline "We Handle the Plans and Engineering". This deals with the structural/permit worry behind wall removal. Started about 2026-12-11. — [Meta Ad Library](https://www.facebook.com/ads/library/?id=30034697696123364)
9. **BluBird Renovations**, headline "2 Slots Left to Finish by Summer 2027". Scarcity/timeline framing in a whole-home remodel search. Started about 2026-12-17. — [Meta Ad Library](https://www.facebook.com/ads/library/?id=1702774681580918)
10. **Lamont Bros. Design & Construction**, headline "Transform Your Home with Lamont Bros.". A design-build firm. Started about 2026-11-25 and still active. — [Meta Ad Library](https://www.facebook.com/ads/library/?id=1125978290422664)
- A content publisher (not a contractor), "Fancy Pants Homes Today/Daily", runs "16 Open-Concept Remodel Mistakes Residential Architects Are Now Paid to Undo in Upscale Homes" across several ads. This shows "open concept regret" is a live talking point in the feed. It is not a contractor ad. — [Meta Ad Library](https://www.facebook.com/ads/library/?id=1643444120379265)
- Meta's US keyword search showed about 1,097 ads for "open concept remodel" (all statuses) and about 4,077 active ads for "whole home remodel". These are Meta's estimated counts and include noise. — Meta Ads Library API via ads_library_search (no public URL)

### Inferences
- The open-concept/wall-removal topic is being advertised right now by small local remodelers. Their headlines name the job plainly ("Wall-Removal Remodel", "Open Concept Kitchen Remodel") rather than using lifestyle language. Jones's "layout doesn't match how the family lives" framing is more emotional, and the bold headline on the collage could carry it as a point of difference.
- The publisher's "open-concept mistakes" content hints that some homeowners are wary of fully open plans. "Rooms connect better", which is Jones's wording, avoids the "everything open" cliché.

### Gaps
- The on-image text, the CTA button and whether each one is a single image, collage or carousel. I couldn't verify any of these (403 on the Ad Library, no creative fields from the tool).
- No run-time data, so I can't say which of these performs.

## What headline and layout patterns repeat across the best ones?

### Takeaway
I can only identify headline patterns from link titles, since I saw no layouts. Five patterns repeat: (1) name the job plainly, (2) local plus service, (3) a low-friction offer (free walkthrough/estimate/quote/3D design), (4) a before-to-after progression sequence, and (5) a price anchor or scarcity hook.

### Cited Findings
- Name the job plainly: "Swipe to See This Wall-Removal Remodel" (KLM LLC), "Open Concept Kitchen Remodel" (Creekside). — [KLM](https://www.facebook.com/ads/library/?id=4490501271260585); [Creekside](https://www.facebook.com/ads/library/?id=1887040796044225)
- Local plus service: "Whole-Home Remodeling in Denver" (JT Home Building), "Free Quote in Orange County" (Home Improvement page). — [JT](https://www.facebook.com/ads/library/?id=1165260979586915); [Home Improvement](https://www.facebook.com/ads/library/?id=1658177088616937)
- Free low-friction offers: "Whole-Home Renovation? Free Walkthrough" (A & E), "Claim Free Concept Design & Exclusive Offer" (A&A Remodel LLC; the same headline appears on Reno bros), "$1,500 off + free 3D design" (ITouch Renovation), "Plan Your Home Upgrade: FREE Quote + 3D Preview" (MAC Property Redevelopments). — [A & E](https://www.facebook.com/ads/library/?id=2376701403114657); [A&A Remodel](https://www.facebook.com/ads/library/?id=3430571697249534); [Reno bros](https://www.facebook.com/ads/library/?id=2330375647752805); [ITouch](https://www.facebook.com/ads/library/?id=1822692019302174); [MAC](https://www.facebook.com/ads/library/?id=2934371376943455)
- Progression sequence: "Before | Demo Day | Taking Shape | After | Free estimates" (JJS), "From Dated Oak to White + Navy" (Cactus). — [JJS](https://www.facebook.com/ads/library/?id=1713861236745009); [Cactus](https://www.facebook.com/ads/library/?id=1580201254128335)
- Price anchor or scarcity: "Full home remodeling starts at just $59,997" (HD Remodel), "2 Slots Left to Finish by Summer 2027" (BluBird). — [HD Remodel](https://www.facebook.com/ads/library/?id=1985599565749497); [BluBird](https://www.facebook.com/ads/library/?id=1702774681580918)
- The same "Claim Free Concept Design & Exclusive Offer" headline appears on two unrelated pages (A&A Remodel LLC, Reno bros), and "Up To $2000 OFF Your Kitchen Remodel" appears on three (Renovate Home Solutions, Viva Home, Fine Element Construction). This points to shared agency templates. — [Renovate Home Solutions](https://www.facebook.com/ads/library/?id=1843557930264390); [Viva Home](https://www.facebook.com/ads/library/?id=1596959102472628); [Fine Element](https://www.facebook.com/ads/library/?id=3283243915204808)

### Inferences (what a designer could borrow for the Jones 4:5 collage)
- From JJS/Cactus: put a small "BEFORE" / "AFTER" label on two tiles of the 3 to 4 photo grid, so the collage reads as a change and not just a gallery. This fits the "layout doesn't match anymore" idea well if a pre-remodel photo exists. (Not verified against Jones's DSC07266 to DSC07273 set.)
- From Creekside/KLM: a short sub-label naming the job ("WALL REMOVED • OPEN LAYOUT") under the emotional headline, so viewers know what work was done.
- From A & E / MAC: the "free walkthrough/quote" offer supports Jones's existing "GET YOUR FREE QUOTE TODAY" CTA, so keep it.
- These are hypotheses for the designer. None was checked visually.

### Gaps
- Real layout patterns (grid structure, gutters, logo placement, type treatment). I couldn't see any creative, so I can't say whether the best remodel collages use 3-up, 4-up or a hero-plus-two grid.
- Swipe-file sites (Foreplay, Swipe File, Ads of the World) weren't checked because I hit the tool budget.
- Next step: open the 10 links above in a browser, screenshot them, check "Started running on" for each advertiser's older ads, and re-run Atria (sort `most_active`, filter `Home Improvement & Garden`, image format) when the allowance resets.
