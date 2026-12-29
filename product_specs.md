# Desktop Mechanical Pinball Machine (“Tabletop One-Ball Pinball”)

## 1. Product Overview

A fully mechanical, human-powered desktop pinball machine with no electrical parts whatsoever. A single steel ball is launched up a shooter lane by a spring-loaded plunger that the player pulls and releases, then played with two flippers that are driven by push-buttons set into the left and right side walls of the cabinet. The ball rolls by gravity over an inclined playfield populated with recoil bumpers, rubber slingshot posts, rebound targets and rubber obstacles, is batted back into play by the flippers, and — when it drains past the flipper gap — is automatically guided by an inclined return rail back into the front of the shooter lane, ready for the next launch. The cycle repeats indefinitely with no power source other than the player's hands.

Overall appearance: a compact, open-topped wooden cabinet with a glazed, graphics-printed playfield, chrome trim rings around the bumpers, coloured rubber rings, two shiny aluminium flippers, a chrome-plated ball, a knurled plunger knob protruding from the front face, and two round side buttons. A small decorative backbox with a printed backglass sits at the rear.

## 2. Coordinate System, Orientation and Overall Dimensions

All dimensions are in millimetres. All positions on the playfield are given in a **playfield frame** whose origin is the front-left corner of the playfield's upper surface:

- **+X** = to the player's right,
- **+Y** = toward the back of the machine (away from the player),
- **Z = 0** = the playfield's upper surface, with **+Z** pointing up, perpendicular to the playfield plane.

The whole machine (cabinet, playfield, mechanism) is a rigid body tilted about the X axis so that the **front is lower than the back by 6.5°** (the playfield plane rises 6.5° from horizontal in the +Y direction). All "above/below the playfield" statements are measured perpendicular to that plane.

Overall envelope (measured along the playfield frame):

| Feature | Value |
|---|---|
| Cabinet outer width (X) | 326 |
| Cabinet outer length (Y) | 596 |
| Playfield usable surface | 290 (X) × 560 (Y) |
| Cabinet wall height above playfield | 30 |
| Cabinet total depth from wall top to cabinet bottom | 102 |
| Overall machine height off the desk, front edge | ≈ 87 |
| Overall machine height off the desk, rear edge | ≈ 154 |
| Height including backbox | ≈ 300 |
| Playfield incline | 6.5° |

Proportions: the playfield is roughly 1 : 1.93 (width : length), i.e. a classic "narrow-body" pinball proportion scaled down to desktop size.

## 3. Component Specifications

### 3.1 Cabinet Shell

- **Geometry:** An open-topped rectangular box. 18 mm thick walls on all four sides (left, right, front, back) forming an inner cavity of exactly 290 × 560 mm; a 12 mm thick bottom panel closes the underside.
- **Dimensions:** Outer 326 × 596 mm; walls rise to Z = +30 above the playfield surface; the bottom panel's inner (upper) face is at Z = −60, its outer face at Z = −72.
- **Position:** Encloses the playfield panel and mechanism.
- **Features:** A 22.5 mm diameter through-bore in the front wall centred at X = 278, Z = +8, through which the plunger slides. An 8.5 mm through-bore in the left wall at Y = 153, Z = −23, and a matching bore in the right wall at Y = 153, Z = −23, for the flipper push-buttons. Four 12 × 12 mm support cleats (running along the left and right inner walls at Z = −24 to −12) carry the playfield panel. The inner top-right corner is square (a separate guide insert rounds it off — see 3.4).
- **Function:** Structure, ball containment (30 mm high walls stop the 16 mm ball), and mounting for all other parts.

### 3.2 Cabinet Feet (4 off)

- **Geometry:** Cylindrical rubber feet, 32 mm diameter, with a central M6 mounting stud.
- **Dimensions & Position:** Front pair 15 mm tall, rear pair 82 mm tall, inset 30 mm from the cabinet's outer corners beneath the bottom panel.
- **Function:** Sets the 6.5° playfield incline (67 mm rise over 596 mm) and provides non-slip contact with the desk.

### 3.3 Playfield Panel

- **Geometry:** A flat 12 mm thick plate filling the cabinet's inner cavity (290 × 560 mm) with the top-right corner cut back along the R70 arc described in 3.4. Top face = Z 0, underside = Z −12.
- **Dimensions:** 290 × 560 × 12 mm.
- **Features:** A smooth, high-gloss printed playing surface; a shallow groove/rebate around its perimeter where the perimeter walls sit; screw holes for the divider, drain rail, bumper posts, target brackets and flipper shafts.
- **Function:** The playing surface. It is deliberately slick (melamine-faced or lacquer-finished) so that a chrome ball overcomes rolling resistance on the 6.5° slope.

### 3.4 Top-Right Corner Deflection Guide

- **Geometry:** A solid triangular corner insert whose inner face is a concave quarter-arc of radius **R = 70 mm** centred at (X = 220, Y = 490). The arc runs from the right wall at (290, 490) to the back wall at (220, 560).
- **Dimensions:** 30 mm tall (Z 0 to +30), body extends to fill the cabinet corner behind the arc.
- **Position:** Top-right inner corner of the playfield.
- **Function:** Catches the ball fired up the shooter lane (which travels at X ≈ 278) at approximately (278, 512) and smoothly redirects it from the +Y direction to the −X direction so it races across the top of the playfield.

### 3.5 Corner Hood (clear cover)

- **Geometry:** A flat 3 mm clear acrylic plate, 90 × 85 mm with one corner following the R70 arc, screwed down onto the tops of the right wall, back wall and corner guide.
- **Position:** Horizontal, at Z = +30 to +33, covering the region X 220–290, Y 480–560.
- **Function:** Stops the fast-launched ball from hopping over the wall at the corner deflection.

### 3.6 Shooter Lane Divider

- **Geometry:** A straight vertical wall, 5 mm thick, 22 mm tall (Z 0 to +22), with a chamfered/rounded nose (R 2.5) at its front end.
- **Dimensions & Position:** Occupies X 261–266, running from Y = 86 to Y = 470.
- **Function:** Separates the 24 mm wide shooter lane (X 266–290) from the play area (X 0–261) and keeps the launched ball on the lane.

### 3.7 Drain Return Rail

- **Geometry:** A straight vertical wall, 6 mm thick, 16 mm tall (Z 0 to +16), running in a straight line from (X = 0, Y = 190) to (X = 254, Y = 56); it is angled 27.8° to the X axis.
- **Position:** Across the front of the playfield, leaving a triangular dead zone between itself and the cabinet's front wall that the ball cannot enter.
- **Function:** Receives every drained ball on its uphill face. Because the playfield drops toward −Y and the rail is oblique, the component of gravity along the rail (equivalent to a 3.0° down-slope) carries any drained ball steadily rightward to the rail's free end at (254, 56), from where it passes into the shooter lane.

### 3.8 One-Way Lane Gate

- **Geometry:** A spring-steel flap 28 mm long × 20 mm tall × 0.6 mm thick, pivoting on a vertical 3 mm steel pin at the divider's nose (X = 261, Y = 86). A small steel stop pin limits its travel.
- **Position:** Spans the 30 mm wide passage between the drain rail's free end (254, 56) and the divider's nose (261, 86).
- **Function:** Swings inward (toward +X, into the shooter lane) when a slow draining ball pushes it, allowing the ball to enter the lane; a ball travelling up the lane presses it against its stop, so the lane cannot leak into the play area.

### 3.9 Steel Ball

- **Geometry:** Sphere.
- **Dimensions:** Ø 16.00 mm, mass ≈ 16.7 g, polished chrome steel.

### 3.10 Plunger Assembly

Consists of a plunger rod/pusher, a spring, a guide bore and a knob:

- **Pusher + rod (one part):** Ø 8 mm stainless rod, 140 mm total length. Its inner (front) end carries a **pusher plate**: Ø 22 mm, 6 mm thick, with a slightly concave spherical face (R 25, 1.5 mm deep) facing +Y. The plate runs inside the 22.5 mm bore of the front wall, so the plate itself acts as the plunger's guide.
- **Position:** Rod axis at X = 278, Z = +8 (the ball's centre height), parallel to Y. At rest the pusher plate's front face lies at **Y = 25**; full pull-back stroke = 40 mm (plate face retreats to Y = −15). The pusher plate (22 mm wide in a 24 mm lane) is wide enough that the 16 mm ball can never slip past it on either side.
- **Compression spring:** Ø 20 mm OD, 0.8 mm music wire, free length 110 mm, rate ≈ 0.06 N/mm, installed at 60 mm length (≈ 2.5 N preload) between the front wall's outer face and a collar on the rod. Fully pulled it compresses to 20 mm. Stored energy ≈ 0.15 J, giving the ball a launch speed of roughly 4 m/s.
- **Knob:** Ø 26 mm × 14 mm tall knurled acetal knob on the rod's outer end, protruding from the front face of the cabinet.
- **Function:** Player pulls the knob back 40 mm and releases it; the spring drives the plate forward into the ball resting at Y-centre = 33 and launches it up the lane.

### 3.11 Ball Rest Position (reference)

With the plunger at rest, the ball sits on the lane floor (playfield surface) against the pusher plate, centre at (X = 278, Y = 33, Z = 8). If the plunger is pulled back, the ball rolls forward down the 6.5° slope and waits against the cabinet's front wall (centre at Y = 8); when the plunger is released, the plate re-engages its rear face and pushes it the full stroke.

### 3.12 Left Flipper Assembly and Right Flipper Assembly

Mirror images of one another. Each consists of a shaft, a blade with rubber ring, a crank and a return spring.

- **Shaft:** Ø 6 mm stainless steel, running perpendicular to the playfield, from Z = +10 down to Z = −28 (38 mm long). It passes through a 6.1 mm bore in the playfield panel.
- **Blade:** Aluminium, overall length 40 mm from the pivot, width 18 mm at the hub tapering to 11 mm at the tip, 9 mm thick; underside at Z = +1, top face at Z = +10 so it strikes the ball at its centre height (Z = 8). A 14 mm diameter × 9 mm hub boss surrounds the shaft; the blade extends 5 mm behind the pivot. A 4 mm diameter silicone rubber ring is seated in a perimeter groove (total effective width 26 mm at the hub, 19 mm at the tip).
- **Pivot positions:** Left flipper pivot at **(X = 83, Y = 175)**; right flipper pivot at **(X = 178, Y = 175)**.
- **Rest attitude:** each blade points inward and toward the player at **25° below the X axis**. Left tip at (119.3, 158.1); right tip at (141.8, 158.1). The gap between the two tips is **22.5 mm** (1.4 ball diameters) centred on X = 130.5 — wide enough for the ball to drain through, narrow enough to be playable.
- **Flipped attitude:** each blade rotates **45° upward** about its shaft (left flipper rotates counter-clockwise seen from above; right flipper clockwise), so both tips rise to Y ≈ 188.7 at 20° above the X axis.
- **Crank:** a 6 mm thick steel flat bar, 22 mm long, rigidly clamped to the bottom of the shaft at Z = −26 to −20 (mid-plane Z = −23), terminating in a 6 mm diameter nylon roller knob. **At rest both cranks point directly toward the player (−Y):** the left crank knob is centred at (83, 153), the right at (178, 153). When the flipper is flipped, the left knob swings to (98.6, 159.4) and the right knob to (162.4, 159.4) — each moving 15.6 mm horizontally away from its own side wall.
- **Return spring:** an extension spring (Ø 6 mm OD, 0.6 mm wire, free length 40 mm, ≈ 0.2 N/mm) hooked between an eye on the crank and a fixed anchor post on the cabinet underside, holding the blade firmly against its rest stop.
- **Function:** Blades strike and propel the ball; cranks convert the horizontal push of the side buttons into 45° of blade rotation.

### 3.13 Left Push-Button Assembly and Right Push-Button Assembly

Mirror images. Each button is a plunger set into a side wall, coaxial with the playfield's X axis, at **Y = 153, Z = −23** — i.e. directly outboard of its flipper crank, just below the playfield plane.

- **Cap:** Ø 24 mm × 8 mm tall domed acetal cap, protruding 10 mm from the wall's outer face.
- **Shaft:** Ø 8 mm stainless rod. Left shaft length 100 mm (from the cap, through the 8.5 mm wall bore, ending at X = 79, i.e. touching the left crank knob). Right shaft length 115 mm (ending at X = 182, touching the right crank knob).
- **Return spring:** Ø 12 mm OD, 0.8 mm wire, free length 32 mm, ≈ 0.5 N/mm compression spring, trapped around the shaft between the wall's inner face and a fixed collar on the shaft; installed length 22 mm (≈ 5 N preload).
- **Guides:** a bronze bushing press-fitted in each side-wall bore, plus one nylon guide block under the playfield 30 mm behind the shaft's inner end, so the shaft cannot buckle under the side load from the crank.
- **Stroke:** 16 mm of inward travel, which drives the crank through its 45° swing.
- **Function:** The mechanical side buttons the player operates; they push the flipper cranks directly and are returned by their own springs plus the flipper return springs.

### 3.14 Recoil Bumpers (3 off)

- **Geometry:** Each bumper = a fixed Ø 12 mm steel post, 34 mm tall, pressed into the playfield; a compression spring (Ø 18 mm OD, 0.8 mm wire, free length 20 mm, installed 14 mm) around the post sitting on the playfield; and a free-floating acetal cap: Ø 28 mm outside, Ø 12.4 mm bore, 16 mm tall (Z 2 to +18), free to slide and tilt on the post, held down by the spring and retained by a Ø 20 mm washer and M6 screw at the post's top. A 4 mm diameter silicone rubber ring is seated in a groove around the cap at Z = +8 (ball centre height).
- **Positions (cap centres):** (X = 70, Y = 410), (X = 130, Y = 450), (X = 190, Y = 410). Nearest-neighbour spacing ≈ 72 mm, i.e. 44 mm of clear passage between caps.
- **Function:** The cap wobbles and compresses its spring on impact and springs back, kicking the ball away — a genuine passive "pop" characteristic achieved with no power.

### 3.15 Rubber Posts (2 off)

- **Geometry:** Ø 10 mm × 30 mm tall acetal posts with a 4 mm diameter rubber ring seated in a groove at Z = +8 (ring OD 18 mm).
- **Positions:** (X = 108, Y = 330) and (X = 153, Y = 330).
- **Function:** Elastically scatter the ball on the way down from the bumpers.

### 3.16 Slingshot Posts and Rubber Bands

- **Posts:** 4 off, Ø 8 mm × 28 mm tall acetal posts with a 3 mm deep groove at Z = +8. Positions: left pair at **(40, 250)** and **(46, 200)**; right pair at **(221, 250)** and **(215, 200)**.
- **Bands:** 2 off Ø 3 mm silicone rubber bands, each stretched taut between one pair of posts at Z = +8 (left band ≈ 50.4 mm long, right band ≈ 50.4 mm long), forming springy near-vertical walls flanking the flippers.
- **Function:** Classic passive slingshots — the ball rebounds off the bands toward the centre of the playfield. The clear gap between the lower slingshot post (edge at X = 50) and the left flipper hub (edge at X = 77) is ≈ 27 mm, enough for the ball to reach the flipper along the inlane.

### 3.17 Rebound Target Bank (3 off)

- **Geometry:** Three flat vertical plates, each 6 mm thick (X direction) × 26 mm wide (Y direction) × 30 mm tall, mounted on small brackets fixed to the playfield, with a 2 mm thick rubber facing on their +X faces.
- **Positions:** Plate faces at X = 30; plate centres at Y = 470, 505 and 540.
- **Function:** The ball arriving leftward along the back wall strikes the +X faces and is rebounded back into the bumper cluster.

### 3.18 Backbox and Backglass

- **Geometry:** A rectangular box 326 mm wide × 60 mm deep × 140 mm tall sitting on top of the cabinet's back wall, with a 3 mm printed acrylic backglass let into its front face and a solid back.
- **Position:** Above the rear wall, top of the box at ≈ 300 mm above the desk.
- **Function:** Decorative only; carries the game's artwork and an instruction card ("PULL PLUNGER — USE SIDE BUTTONS").

## 4. Component Relationships and Assembly

- The playfield panel sits inside the cabinet on the 12 × 12 mm cleats; its top face is flush with the datum plane and the cabinet walls rise 30 mm above it, forming the ball boundary on the left (X = 0), right (X = 290), back (Y = 560) and front (Y = 0).
- The corner deflection guide (3.4) is fixed into the top-right corner so its R70 concave face is continuous with the right and back walls; the acrylic hood (3.5) screws onto the wall tops above it.
- The shooter lane is the 24 mm wide strip X 266–290, bounded left by the divider (3.6) and right by the right wall; the plunger (3.10) is coaxial with the lane centreline (X = 278) at ball-centre height, its pusher plate reaching 25 mm into the lane from the front wall.
- The drain rail (3.7) runs from the left wall to a free end 30 mm short of the divider's nose, defining the only passage between the play area and the shooter lane; the one-way gate (3.8) covers that passage and is pivoted on the divider's nose.
- The flipper shafts pass vertically through the playfield panel; the blades are on top of the panel with 1 mm clearance, the cranks hang 20–26 mm beneath it.
- The button shafts lie at Z = −23, exactly at crank mid-plane height; each shaft's flat inner end bears on its crank's nylon roller knob with a 0 mm gap at rest, so any inward button movement immediately rotates the flipper with no free play.
- The left button is in the left wall, pushing in the +X direction; the right button is in the right wall, pushing in the −X direction. Both cranks point −Y at rest, so each push produces the correct (mirror-image) blade rotation.
- The bumpers, rubber posts, slingshot posts and target bank stand on the playfield between the top corner guide and the flippers, leaving a continuous, ball-width-plus ball path down the centre, the left side and the right side.
- The backbox rests on the rear wall and is fastened through the wall into the cabinet.

## 5. Mechanical Functionality

**Loading and launching.** With the plunger at rest, the ball rests on the lane floor against the Ø 22 mm pusher plate (centre at Y = 33). The player pulls the knurled knob back 40 mm; the ball follows the plate down the slope and stops against the front wall. Releasing the knob lets the spring drive the plate forward; it strikes the ball's rear face and launches it up the 24 mm wide lane at roughly 4 m/s. The ball climbs the 6.5° lane, is caught by the R70 corner guide at about (278, 512), and is redirected into the top of the playfield travelling left along the back wall — its ~0.15 J of launch energy being far more than the 0.01 J needed to climb the lane.

**Play.** The ball crosses the top of the playfield, strikes the rebound target bank on the left, drops into the triangle of three recoil bumpers, ricochets off the rubber posts and slingshot bands, and runs down toward the flippers along the side walls or the middle.

**Flipping.** Pressing a side button 16 mm inward pushes the Ø 8 mm shaft against the crank's nylon roller. The crank (22 mm radius) converts that 15.6 mm push into 45° of shaft rotation, swinging the blade from 25° below horizontal to 20° above. The silicone rubber ring on the blade transfers the blow to the ball; the tip speed at typical hand pressure is enough to send the ball back to the top of the playfield. Releasing the button lets the button's return spring and the flipper's extension spring snap the blade back against its rest stop. Both flippers work independently and simultaneously.

**Draining and automatic return.** A ball that falls past the 22.5 mm flipper-tip gap lands on the drain rail's uphill face. The playfield's 6.5° slope combined with the rail's 27.8° skew produces a 3.0° effective down-slope along the rail, so the ball rolls steadily right, travels the length of the rail, passes the free end at (254, 56), pushes the one-way gate open, drops into the shooter lane, and rolls down the lane until it settles against the plunger's pusher plate. No manual ball handling is ever required — the machine re-arms itself.

**One-way protection.** A ball fired up the lane cannot escape into the play area at the gate: the gate's flap is pressed against its stop by the ball's own motion. The 22 mm pusher plate prevents the ball from ever becoming trapped in front of the plunger, and the drain rail prevents it from entering the dead triangle between the rail and the front wall.

## 6. Materials and Appearance

- **Cabinet:** 18 mm birch plywood with a satin black or dark-cherry lacquer finish; the side walls carry the two round buttons; the front face shows the chrome plunger rod and the knurled knob.
- **Playfield:** 12 mm MDF, high-gloss lacquered, screen-printed with lane markings, a starburst around the bumpers and scoring zones.
- **Playfield furniture:** brushed-aluminium flipper blades with bright silicone rubber rings; chrome-plated bumper posts with coloured (red/yellow/blue) rubber rings; black acetal posts with red rubber bands and target faces.
- **Hardware:** stainless-steel shafts and pins, chrome-plated steel ball, zinc-plated springs, black rubber feet, clear acrylic hood and backglass.
- **Backbox:** printed artwork with a vintage sci-fi or racing theme.
- Symmetry: the layout is symmetric left-to-right except for the shooter lane on the right and the target bank on the left, which is the standard asymmetric pinball arrangement.

## 7. Design Assumptions

1. **Purely mechanical, single ball.** No solenoids, batteries, scoring, or electronics of any kind; the "pop" of the bumpers comes from springs and the slingshots from stretched rubber. One 16 mm ball is supplied.
2. **Ball size.** Ø 16 mm chrome steel was chosen instead of the full-size 27 mm ball to suit desktop scale; all slot widths, lane width (24 mm), flipper gap (22.5 mm) and clearance dimensions are derived from it.
3. **Playfield incline.** 6.5° via 15 mm front and 82 mm rear feet — the standard playable pinball angle.
4. **Cabinet size.** 326 × 596 × ~154 mm free-standing envelope — sized to fit a desk while keeping a real pinball-like 1 : 1.93 playfield ratio.
5. **Flipper geometry.** 40 mm blades, 25° rest angle, 45° throw, 22 mm cranks and 16 mm button stroke were chosen to give a 1 : 1.02 button-to-flipper mechanical advantage at hand-comfortable travel.
6. **Spring rates.** Plunger ≈ 0.06 N/mm (≈ 4 m/s launch), button return ≈ 0.5 N/mm, flipper return ≈ 0.2 N/mm, bumper ≈ 0.3 N/mm. Exact rates may be tuned ±30 % without changing the geometry.
7. **Automatic ball return** via the inclined drain rail plus a one-way gate was chosen over a manual ball tray so the machine can be played continuously; the rail's 3.0° effective skew keeps a chrome ball moving against typical rolling resistance.
8. Clearances: 4 mm side clearance in the shooter lane, 1 mm flipper-to-playfield gap, 30 mm wall height and the acrylic corner hood are all provisions against the ball jumping out at launch speed.
