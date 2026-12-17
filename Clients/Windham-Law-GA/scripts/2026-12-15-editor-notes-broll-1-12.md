# Windham Law: Editor notes + AI B-roll prompts, #1 to #12

Goes with the rewritten scripts in `2026-12-15-scripts-rewrite.md`. #13 has its own brief (`13-georgia-southern-brief.md`).

## Rules for every video
- Format 9:16 Reel. Ben on camera at least 50% of the runtime. Cutaways 1 to 3 s.
- Captions: white, bold, lower third, 2 to 4 words per card, matching Ben's audio exactly.
- Key numbers and myth/fact calls get a full-screen text card, about 1.5 s.
- One look for all AI B-roll: cool, slightly desaturated grade, light film grain.
- Close: hold on Ben 1 s, then lower third "Ben F. Windham, Trial Lawyer" + phone number + "Free consultation."
- Results lines ($7.5M, 90%) carry "Past results don't guarantee future outcomes" on screen.
- Add a small "Dramatization" tag on any AI shot of a crash, truck or road.
- AI B-roll is for text-to-video tools (Veo, Kling, Runway, Sora), 9:16, 4 to 5 s, no audio. Generate 2 to 3 takes per prompt and keep the cleanest.
- Negative prompt for every shot: "no faces in focus, no logos, no readable text, no license plates, no blood, no injured people."

**Color grading (from the client: a conversion LUT alone won't be enough)**
- Footage specs (from the camera metadata): Sony S-Log3 / S-Gamut3.Cine, 4K, 29.97 fps, 10-bit 4:2:2. Very flat, so it has room to grade.
- Step 1: set the color space, not a generic LUT. Premiere: Color Space Override to S-Gamut3.Cine / S-Log3. Resolve: a Color Space Transform node (S-Gamut3.Cine / S-Log3 to Rec.709).
- Step 2: on the base correction, fix exposure and white balance before any look.
- Step 3: put Ben's skin on the vectorscope skin line. No orange or magenta cast.
- Step 4: shape contrast with curves and do a light saturation pass. Keep it natural; this is an attorney talking to camera. Watch for milky blacks and clipped window highlights.
- Step 5: match all 8 clips (RFM3901 to RFM3908) to one hero shot of Ben so the look doesn't shift between videos.
- Grade the AI B-roll to match Ben's footage, not the other way around.
- Test one export on a phone at full brightness before the full batch.

---

## Reactions (#1 to #6)

**Editor notes for all six**
- Layout: reference clip on top half, Ben on bottom half (green-screen or split). Reference clip on screen 5 s max, then Ben full screen.
- Open on the on-screen hook text over the first frame of the reference clip.
- Freeze the reference clip on the key moment (impact or near miss) with a red circle while Ben gives his call.
- Fault call gets a full-screen verdict card (e.g. "Trucker's fault", "Both", "Close call").
- Fast but not frantic: one sound hit on the freeze frame, light bed under Ben.
- Reference clips belong to other creators. Use them only through Stitch or Duet, or with permission. If not cleared, swap in the AI recreation shots below.
- Patrick reviews every reaction cut with Ben before it goes out.

### #1 Semi hits bucket truck
| # | Under line | Shot | Prompt |
|---|-----------|------|--------|
| R1-1 | Hook (if reference not cleared) | Bucket truck at work | Vertical 9:16 shot of an unbranded white utility bucket truck parked on a two-lane road shoulder, the bucket raised near power lines, orange cones around it, overcast daylight, static wide shot, no workers visible in detail |
| R1-2 | Hook (if reference not cleared) | Semi approaching | Vertical 9:16 low angle shot of an unbranded semi truck approaching on a two-lane highway toward a parked utility truck with cones, slight motion blur, tense mood, overcast light |
| R1-3 | "you've got a trucker, he's taking a left" | Two work vehicles | Vertical 9:16 split composition of an unbranded semi truck cab on the left and a utility bucket truck on the right, both parked, golden hour, symmetrical framing |
| R1-4 | Closing text "The company can be on the hook too" | Two office buildings | Vertical 9:16 slow crane up over two plain unmarked corporate buildings side by side at dusk, lit windows, no signs |

### #2 Sedan ignores the wide-turn warning
| # | Under line | Shot | Prompt |
|---|-----------|------|--------|
| R2-1 | Hook | Trailer warning | Vertical 9:16 close-up of the rear of an unbranded semi trailer with a blank yellow warning sign and reflective tape, city intersection behind, daylight, slow push in, sign has no readable text |
| R2-2 | Hook (if reference not cleared) | Wide turn | Vertical 9:16 overhead drone shot of a semi truck making a wide right turn at a city intersection while a small sedan pulls into the gap on its right side, daylight, slow motion |
| R2-3 | "any jury, any state" / "a jury is going to find negligence" | Jury box | Vertical 9:16 slow dolly past an empty jury box in a wood-paneled courtroom, soft window light, no people |

### #3 Car squeezes between trucks (organic)
| # | Under line | Shot | Prompt |
|---|-----------|------|--------|
| R3-1 | Hook (if reference not cleared) | Squeeze | Vertical 9:16 drone shot of a small car squeezing into a narrow gap between two unbranded semi trucks on a multi-lane highway, daylight, tense, slow motion |
| R3-2 | Closing text "A straight answer on your case" | Desk | Vertical 9:16 shot of a lawyer's desk with an open legal pad and pen, warm lamp light, slow push in, no people |

### #4 Racing the yellow light
| # | Under line | Shot | Prompt |
|---|-----------|------|--------|
| R4-1 | Hook | Yellow light | Vertical 9:16 low angle close-up of a traffic light switching from green to yellow against a dusk sky, cars blurred below, slow motion |
| R4-2 | Hook (if reference not cleared) | Left turn | Vertical 9:16 overhead drone shot of a city intersection at dusk, one car turning left as another car speeds straight through on yellow, the cars near each other, motion blur, no impact |
| R4-3 | "50% or more at fault" | Split pie | Vertical 9:16 minimal studio shot of a white ceramic plate with a round cake cut into two uneven slices on a dark background, top-down, slow rotation, no text |

### #5 E-bike on the sidewalk
| # | Under line | Shot | Prompt |
|---|-----------|------|--------|
| R5-1 | Hook (if reference not cleared) | E-bike | Vertical 9:16 tracking shot of an e-bike rider seen from behind riding fast along a suburban sidewalk past driveways, daylight, rider's face not visible, motion blur |
| R5-2 | "a duty to look both ways and yield" | Driveway | Vertical 9:16 shot from inside a car backing out of a residential driveway, view through the rear window toward the sidewalk, daylight, slow |
| R5-3 | "you're going 22 miles an hour" (alt) | Doorbell cam | Vertical 9:16 wide fisheye shot in the style of a doorbell camera looking at a suburban sidewalk and driveway, daylight, slight distortion, no people, no timestamp text |

### #6 Stop-sign right of way
| # | Under line | Shot | Prompt |
|---|-----------|------|--------|
| R6-1 | Hook | Four-way stop | Vertical 9:16 drone shot over a quiet four-way stop intersection in a Georgia neighborhood, two vehicles stopped at opposite signs, daylight, slow orbit |
| R6-2 | Closing text "Witnesses and video prove it" | Evidence | Vertical 9:16 close-up of a phone on a car seat playing blurry dashcam footage of an intersection, shallow depth of field, no readable text |
| R6-3 | "then it's on you" (alt) | Dented bumper | Vertical 9:16 close-up of a dented car front bumper and cracked headlight in a parking lot, overcast light, slow push in, no plate |

---

## #7 What to do after a car crash

**Editor notes**
- Paid cold-traffic ad, so the hook text "Car crash. What now?" sits on screen from frame 1.
- Number each step on screen: "Step 1: Call a lawyer", "Step 2: Bring what you have", and so on.
- B-roll under each step, back to Ben for every "me" line ("you talk to me, not a case manager").
- "We file in about 90% of our cases" gets a full-screen card plus the results disclaimer.
- Warmer feel than #13: light, steady bed, clean cuts.

| # | Under line | Shot | Prompt |
|---|-----------|------|--------|
| 7-1 | Hook | After the crash | Vertical 9:16 shot of two cars pulled onto a highway shoulder after a minor collision, hazard lights blinking, dusk, wide static shot, no people in focus |
| 7-2 | Recorded statement / sign anything | Ringing phone | Vertical 9:16 close-up of a smartphone on a kitchen table lighting up with an incoming call from an unknown number, screen text blurred, soft morning light |
| 7-3 | Bring what you have | Phone photos | Vertical 9:16 close-up of a hand scrolling through blurred photos of a damaged car on a smartphone, shallow depth of field, no readable text |
| 7-4 | Bring what you have | Paperwork | Vertical 9:16 top-down shot of a small pile of documents, an insurance card face down, a medical bill with blurred text and car keys on a table, slow push in |
| 7-5 | Calls come to my firm | Law office | Vertical 9:16 shot of a desk phone ringing on a lawyer's desk in a warm small-town law office, wood shelves of law books behind, no people |
| 7-6 | Lock down the evidence | Files | Vertical 9:16 close-up of folders sorted into a file box labeled with a blank tab, warm light, slow |
| 7-7 | Keep going to the doctor | Clinic | Vertical 9:16 shot of an empty clinic exam room with a paper-covered table and soft window light, calm, no people |
| 7-8 | Demand / file suit | Courthouse | Vertical 9:16 low angle shot of the steps and columns of a Georgia county courthouse on a sunny day, slow tilt up, no signs |
| 7-9 | Bills get paid, you get the rest | Relief | Vertical 9:16 shot of an envelope and a cup of coffee on a porch table in morning sun, quiet and hopeful mood, no readable text |

---

## #8 Myth vs Fact: car crashes (7 shorts)

**Editor notes**
- Same template for all 7 so they read as a series: myth statement on a full-screen card, 1 s beat, then a big "MYTH" (red) or "FACT" (green) stamp, then Ben.
- Ben is filmed interview style, looking off camera. Keep it; add "Myth or fact?" as the series title top of frame.
- One B-roll cutaway per short, under Ben's explanation.
- Short 3 ($7.5M) needs the results disclaimer and Ben's confirmation of the case before it goes out.
- Short 4 ("Hell no"): leave it unbleeped unless the platform flags it.

| # | Short | Shot | Prompt |
|---|-------|------|--------|
| 8-1 | No-fault state | Map | Vertical 9:16 slow push in on a vintage paper road map of Georgia on a wood table, warm light, state outline visible, no readable text in focus |
| 8-2 | Traffic ticket | Ticket | Vertical 9:16 close-up of a paper traffic citation tucked under a car windshield wiper, text blurred, overcast light |
| 8-3 | Driver in back | Rear-end | Vertical 9:16 close-up of a car's brake lights flashing on suddenly on a highway, camera behind at bumper height, dusk, slow motion, no plate |
| 8-4 | Recorded statement | Recording | Vertical 9:16 close-up of a smartphone on a table with a voice recorder screen showing a red record button and moving waveform, no readable text, tense mood |
| 8-5 | Bills as you go | Bills | Vertical 9:16 top-down shot of a growing stack of medical bill envelopes on a kitchen counter, text blurred, slow push in |
| 8-6 | Felt fine at the scene | Delayed pain | Vertical 9:16 close-up of a hand pressing on the back of a neck in soft morning light, face out of frame, bedroom background blurred |
| 8-7 | Two years to file | Calendar | Vertical 9:16 close-up of wall calendar pages flipping quickly by themselves, months passing, warm light, no readable text |

---

## #9 Myth vs Fact: trucking (4 shorts)

**Editor notes**
- Same Myth/Fact template as #8, with series title "Trucking: Myth or fact?"
- Short 2 ($750,000 vs $25,000) is the paid hook. Put the numbers side by side on a full-screen card.
- Close each short: "Hit by a truck? Give me a call."

| # | Short | Shot | Prompt |
|---|-------|------|--------|
| 9-1 | Hours of service | Night driving | Vertical 9:16 shot from inside an unbranded semi truck cab at night, dashboard glow, highway lines rushing in the headlights, driver's face out of frame, tired mood |
| 9-2 | $750,000 vs $25,000 | Scale | Vertical 9:16 minimal studio shot of a brass balance scale on a dark background, one side low with a large stack of plain gold coins, the other side high with a few coins, slow orbit, rim light, no text |
| 9-3 | Drug and alcohol testing | Lab | Vertical 9:16 macro shot of sealed sample vials in a rack under cool clinical light, slow rack focus, no labels |
| 9-4 | Pre-trip inspection | Inspection | Vertical 9:16 close-up of a gloved hand with a flashlight checking a semi truck tire and brake chamber at dawn, face not shown, slow push in |
| 9-5 | Pre-trip inspection (alt) | Logbook | Vertical 9:16 close-up of a clipboard inspection checklist and a paper logbook on a truck dashboard, blank grid lines, a pen on top, morning light |

---

## #10 Workers' comp (organic)

**Editor notes**
- Organic only. Ben refers comp out, so the close is "Give me a call, and I'll point you to the right person." No intake claims.
- Hook text "Hurt at work. Your fault?" over Ben from frame 1.
- Exceptions line gets a 3-item text list: "Drunk. High. On purpose."

| # | Under line | Shot | Prompt |
|---|-----------|------|--------|
| 10-1 | Hook | Work injury | Vertical 9:16 shot of a dropped hard hat and work gloves on a concrete warehouse floor, a ladder tipped over behind, dusty light beams, no people |
| 10-2 | Mostly no-fault | Warehouse | Vertical 9:16 slow dolly through an empty warehouse aisle with tall shelves and a parked forklift, morning light, no people |
| 10-3 | Exceptions | Bottle | Vertical 9:16 close-up of an open beer bottle on a workbench next to a hard hat, dim light, no labels |
| 10-4 | Told your employer in time | Form | Vertical 9:16 close-up of a blank incident report form on a clipboard with a pen, text blurred, office light |

---

## #11 Tesla Autopilot

**Editor notes**
- News-style hook. Text "Driver or Tesla?" from frame 1. Don't show Tesla logos or the real crash; use generic EV shots.
- 67 / 33 gets an animated split bar (67% driver, 33% car maker).
- "$243 million" full-screen card. Note on screen: "Verdict under appeal." Recheck the appeal status the day before posting.
- Don't imply Ben worked the case.

| # | Under line | Shot | Prompt |
|---|-----------|------|--------|
| 11-1 | Hook | Self-driving | Vertical 9:16 shot from the back seat of a modern unbranded electric car driving on a highway with hands off the steering wheel, large center screen glowing, daylight, no logos |
| 11-2 | Dropped his phone | Phone | Vertical 9:16 close-up of a smartphone sliding off a car seat into the footwell, motion blur, interior light, no readable screen |
| 11-3 | Through an intersection | Intersection | Vertical 9:16 drone shot of a T-intersection on a Florida Keys road lined with palms at night, a single car's headlights approaching, no impact, dramatization |
| 11-4 | Jury split | Courtroom | Vertical 9:16 slow dolly toward an empty jury box in a modern courtroom, cool light, no people |
| 11-5 | "You're still the driver" | Hands on wheel | Vertical 9:16 close-up of two hands gripping a steering wheel firmly, highway ahead blurred, daylight, no logos |

---

## #12 Braves fan

**Editor notes**
- No MLB, Braves or Truist Park logos, uniforms or footage. Generic ballpark only.
- Hook text "Hit at a ballgame. Your fault?" from frame 1.
- "Not so fast" gets a 1 s beat and a gavel sound.
- Keep "claims" in the caption. The case is undecided, so nothing that implies she won.
- Don't use Ben's "no special baseball rule" take (inaccurate). Don't name the game number; sources conflict.

| # | Under line | Shot | Prompt |
|---|-----------|------|--------|
| 12-1 | Hook | Ballpark | Vertical 9:16 wide shot of a generic baseball stadium at night under bright lights, crowd blurred, no logos, no team colors, no readable signs |
| 12-2 | Hit in the eye | Ball | Vertical 9:16 slow motion close-up of a baseball spinning through the air under stadium lights toward the camera, crowd blurred behind |
| 12-3 | Between innings | Empty field | Vertical 9:16 shot of an empty baseball infield between innings, grounds crew far away and blurred, bright lights, calm |
| 12-4 | Judge threw it out | Gavel | Vertical 9:16 close-up of a wooden gavel resting on a sound block on a judge's bench, soft light, slow push in |
| 12-5 | Ticket doesn't mean you accepted every risk | Ticket | Vertical 9:16 close-up of a generic paper game ticket in a hand at a stadium gate, text blurred, warm evening light |
| 12-6 | "Walking into a store" | Wet floor | Vertical 9:16 low angle shot of a shiny wet floor in a grocery store aisle with a fallen yellow sign lying flat, no people, cool light |
