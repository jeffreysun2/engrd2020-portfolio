---
layout: default
title: Lightweight Pedestrian Truss Bridge
description: ENGRD 2020 | Fall 2026 | Planar design and standard HSS selection
permalink: /projects/truss-bridge/
---

# Lightweight Pedestrian Truss Bridge

*ENGRD 2020 — Fall 2026 | Planar design and standard HSS selection*

## 1. Executive summary and design objectives

The bridge is composed of two identical four-panel Pratt trusses placed at the same level and 2 m apart. A timber deck is supported on top of the top chords. The span of each truss is 12 m and the depth is 2 m. Comparing all the designs shown above, this is the design with the lowest modeled mass, 1,453.72 kg. The lowest value for the calculated factor of safety is **2.377** whereas the estimated maximum value for the combination of the vertical deflections is **22.867 mm**.

The main goal in the design of a bridge is to minimize its weight while satisfying the constraints on stress and deflection. Standard HSS is used throughout. In the main calculations, each side is assumed to be a planar pin-jointed truss. The weight of the deck and transverse steelwork is covered in the joint loads.

The following is a summary of design requirements and results.

| Design Parameter | Specification  | Design result |
|---|---|---|
| Bridge span | 12 m | 12 m |
| Truss height | 2.0–3.0 m | 2.0 m |
| Bridge width | 2.0 m | 2.0 m nominal deck and truss spacing |
| Max. vertical load | 30 kN | 30 kN; 15 kN per side |
| Min. factor of safety | 2.0 | 2.377 for checked components |
| Max allowable vertical deflection | 25 mm | 4.802 mm truss; 22.867 mm estimated deck bound |
| Support conditions | Pin and roller | B0 pin, B4 roller |
| Structural configuration | Planar, pin-jointed | Two identical straight-member planar trusses |
| Rigidity | Rigid | In-plane matrix full rank |
| Self-weight | Included | 14.261 kN modeled dead load |
| Symmetry | About bridge centerline | Identical trusses and symmetric loading |

Let n be the number of panels, h the truss depth, s the selected standard HSS sizes, and t<sub>d</sub> the deck thickness. The design problem is formulated as

<p style="text-align:center;"><strong>min M<sub>total</sub>(topology, n, h, s, t<sub>d</sub>)</strong></p>
<p style="text-align:center;"><strong>FS<sub>min, checked</sub> ≥ 2.0; &nbsp; δ<sub>max</sub> ≤ 25 mm</strong></p>
<p style="text-align:center;"><strong>L = 12 m; &nbsp; B = 2 m; &nbsp; 2 ≤ h ≤ 3 m</strong></p>

In the search, the combined deflection estimate is more restrictive than the truss displacement alone. The sizes of the auxiliary bracing are predetermined; no lateral strength is considered in the check of the safety factor.


## 2. Initial sketches and proposed truss geometry

![Pratt, Howe and X-braced concepts]({{ '/assets/images/truss-bridge/initial-sketches.png' | relative_url }})

*Three initial truss layouts. The crossing diagonals have no joint at their intersection. [All sketches and drawings were created using Microsoft PowerPoint unless otherwise noted. The original PowerPoint file is linked in the **Files** section at the end of this report.]*

Three layouts were considered. For the given gravity load, the Pratt diagonals are almost entirely in tension while the Howe diagonals are almost entirely in compression. Long compression members are prone to buckling before the yielding of the steel. Stiffening is augmented, though at the cost of added weight, by the addition of an X-bracing layout, which adds a second diagonal to each panel. When both diagonals are active, and thus the truss is statically indeterminate. The member forces must be determined by compatibility in addition to equilibrium. The same section library as well as deck assumptions were used for comparison between all three layouts. The deck of the bridge passes over the trusses.    In this case, the deck sits above the trusses, assuming adequate clearance underneath the bridge.


For n panels, there are j = 2(n + 1) joints. The number of members m in Pratt and Howe layouts is m = 4n+1, and in the X-braced layout m = 5n+1 if no joint is present in the crossing of diagonals. With r = 3 support reactions, determinacy count is

<p style="text-align:center;"><strong>d = m + r − 2j</strong></p>
<p style="text-align:center;"><strong>d<sub>Pratt/Howe</sub> = 0; &nbsp; d<sub>X</sub> = n</strong></p>

The count by itself is not sufficient proof of rigidity; the equilibrium matrix also has to be of full row rank.

## 3. Dimensioned engineering drawing

The following is the overall bridge layout (not to scale), showing two longitudinal Pratt trusses connected by transverse framing. 

![Overall bridge layout showing the two longitudinal Pratt trusses and viewing directions for the side elevation and transverse section.]({{ '/assets/images/truss-bridge/overall-layout.png' | relative_url }})

*View A looks across the bridge width at one longitudinal truss; View B looks along the span at a transverse frame. The two drawings below show these perpendicular views.*

![Dimensioned side elevation of the selected Pratt truss with joint and member IDs, span, height, panel lengths, HSS sizes, and support conditions.]({{ '/assets/images/truss-bridge/final-elevation.png' | relative_url }})

*Dimensioned side elevation of one of the two identical longitudinal trusses. All member lengths are measured between joint centerlines; HSS sizes and wall thicknesses are nominal.*

For a span L divided into n equal panels, the geometry is

<p style="text-align:center;"><strong>a = L/n; &nbsp; L<sub>chord</sub> = a; &nbsp; L<sub>vertical</sub> = h</strong></p>
<p style="text-align:center;"><strong>L<sub>diagonal</sub> = √(a² + h²); &nbsp; θ = arctan(h/a)</strong></p>


The diagonal angle of the chosen design turns out to be arctan(2/3) = 33.69°.

The span is subdivided into four equal panels of 12/4 = 3.000 m length. The vertical members are 2.000 m long. The length of the diagonal is √ (3^2 + 2^2) = 3.606 m. The total number of joints is 10, members is 17, and reaction components is 3. Hence m + r = 17 + 3 = 20 = 2j. From the fact that rank(Q)=20 we conclude that the truss is in a state of static determinacy and is stable in its plane. The dimensions are measured between joint centerlines, rather than actual fabrication cut lengths.

| Member group | Quantity per truss | Centerline length (m) | Nominal HSS (in) | Outside dimensions (mm) | Nominal wall (mm) |
|---|---:|---:|---|---|---:|
| Top chord | 4 | 3.000 | 2×2×1/8 | 50.80 × 50.80 | 3.175 |
| Bottom chord | 4 | 3.000 | 1-1/2×1-1/2×1/8 | 38.10 × 38.10 | 3.175 |
| Vertical | 5 | 2.000 | 1-1/2×1-1/2×1/8 | 38.10 × 38.10 | 3.175 |
| Diagonal | 4 | 3.606 | 1-1/2×1-1/2×1/8 | 38.10 × 38.10 | 3.175 |

Both sides use the same member schedule. The transverse beams and bracing span the nominal 2 m bridge width; their quantities and lengths are listed in Section 8.

![Typical transverse section showing the timber deck, floor beam, two trusses, bottom tie and cross-frame bracing.]({{ '/assets/images/truss-bridge/cross-section.png' | relative_url }})

*Typical cross-section at a panel station. The deck is above the trusses, with the cross-frame braces below the walking surface. Member sizes are exaggerated for clarity. Longitudinal plan bracing is not shown.*

## 4. Free-body diagrams and load transfer

### 4.1 Uniform pedestrian load and load transfer

The total pedestrian load of 30 kN acts continuously over the full length of the deck. The timber deck is supported by transverse floor beams at the panel stations. Assuming that the load is transferred through simple supports and in a symmetric manner, the reactions of the beam end are considered as the joint loads of the two longitudinal trusses.


<p style="text-align:center;"><strong>p = P<sub>total</sub>/(LB) = 30/(12 × 2) = 1.25 kN/m²</strong></p>
<p style="text-align:center;"><strong>w<sub>bridge</sub> = pB = 2.50 kN/m; &nbsp; w<sub>side</sub> = pB/2 = 1.25 kN/m</strong></p>

![Continuous deck load and equivalent joint loads]({{ '/assets/images/truss-bridge/uniform-load-transfer.png' | relative_url }})

*The applied uniform pedestrian load and its equivalent joint loads. Dead load is added separately below.*

Let ℓ<sub>j</sub> be the tributary length of station j (a/2 at the ends and a at the interior stations). The pedestrian load transferred to each truss is


<p style="text-align:center;"><strong>P<sub>j</sub> = p(B/2)ℓ<sub>j</sub></strong></p>
<p style="text-align:center;"><strong>P<sub>end</sub> = 1.25 × 1 × 1.5 = 1.875 kN</strong></p>
<p style="text-align:center;"><strong>P<sub>interior</sub> = 1.25 × 1 × 3 = 3.750 kN</strong></p>
<p style="text-align:center;"><strong>Σ P<sub>j</sub> = 2(1.875) + 3(3.750) = 15.000 kN per side</strong></p>


Loads are applied at the joints of the truss. If uniform pressure were applied directly to the upper chord, it would induce bending, and thus would not conform to the idealized pin-jointed model.

### 4.2 Structural self-weight (dead load)

For a steel member i of length L<sub>i</sub>, the nominal mass per meter λ<sub>i</sub> comes from the selected HSS table. Its mass and weight are


<p style="text-align:center;"><strong>m<sub>i</sub> = λ<sub>i</sub>L<sub>i</sub>; &nbsp; W<sub>i</sub> = m<sub>i</sub>g</strong></p>
<p style="text-align:center;"><strong>D<sub>j,steel</sub> = (g/2) Σ<sub>i∈C(j)</sub> λ<sub>i</sub>L<sub>i</sub></strong></p>
<p style="text-align:center;"><strong>D<sub>j,deck</sub> = ρ<sub>d</sub>gt<sub>d</sub>(B/2)ℓ<sub>j</sub> (top joints only)</strong></p>
<p style="text-align:center;"><strong>D<sub>j</sub> = D<sub>j,steel</sub> + D<sub>j,deck</sub>; &nbsp; F<sub>j</sub> = P<sub>j</sub> + D<sub>j</sub></strong></p>

The set C(j) contains all physical steel members in the entire structure that are connected to joint j. The members in C(j) include those connected to joint j as well as transverse members. Constants are g = 9.81 m/s², deck density ρ<sub>d</sub> = 500 kg/m³ and deck thickness t<sub>d</sub> = 0.050 m. Use N and m in all the formulas (use p in N/m²) and then divide all the forces by 1,000 to get kN. Half of the weight of each steel member is attributed to each endpoint. The moment of uniform member weight is preserved by this method in addition to the resultant, while local bending in the primary truss members is neglected.

**Example: diagonal M03 (T0–B1).** Its HSS 1-1/2×1-1/2×1/8 has nominal unit mass 3.27396 kg/m.


<p style="text-align:center;"><strong>m<sub>03</sub> = 3.27396 × 3.60555 = 11.8044 kg</strong></p>
<p style="text-align:center;"><strong>W<sub>03</sub> = 11.8044 × 9.81 = 115.80 N</strong></p>
<p style="text-align:center;"><strong>W<sub>03</sub>/2 = 57.90 N at T0 and B1</strong></p>

![Distributed member weight and its endpoint equivalents]({{ '/assets/images/truss-bridge/self-weight-transfer.png' | relative_url }})

*The distributed gravity load acts vertically at points along the inclined member; the equivalent endpoint loads are also vertical.*

**Example: joint T0 of the left truss.** Three longitudinal members and three transverse members meet here. The full masses of those six members are:

| Connected member | Full mass (kg) |
|---|---:|
| M02: top chord | 13.6167 |
| M03: diagonal | 11.8044 |
| M13: vertical | 6.5479 |
| A01: floor beam | 14.1376 |
| A04: cross-frame brace | 12.8379 |
| A29: plan brace | 16.3652 |
| Total (unrounded values) | 75.3098 |


<p style="text-align:center;"><strong>D<sub>T0,steel</sub> = 75.3098 × 9.81/2 = 369.395 N</strong></p>
<p style="text-align:center;"><strong>D<sub>T0,deck</sub> = 500 × 9.81 × 0.050 × 1 × 1.5 = 367.875 N</strong></p>
<p style="text-align:center;"><strong>D<sub>T0</sub> = 737.270 N = 0.737270 kN</strong></p>
<p style="text-align:center;"><strong>F<sub>T0</sub> = 1.875 + 0.737270 = 2.612270 kN</strong></p>

The same calculation is repeated for all ten joints. The full material schedule is in Section 8.

### 4.3 Combined-load free-body diagrams

![Whole-bridge combined-load FBD]({{ '/assets/images/truss-bridge/global-fbd.png' | relative_url }})

*Equivalent entire-bridge station loads after load transfer, including pedestrian load and dead load.*

![Single-truss combined-load FBD]({{ '/assets/images/truss-bridge/planar-fbd.png' | relative_url }})

*Combined joint loads and reactions on one truss. The diagonal labels show internal axial forces, not extra external loads.*

| Joint | x (m) | Pedestrian (kN) | Dead (kN) | Combined down (kN) |
|---|---|---|---|---|
| B0 | 0.000 | 0.0000 | 0.2681 | 0.2681 |
| B1 | 3.000 | 0.0000 | 0.4544 | 0.4544 |
| B2 | 6.000 | 0.0000 | 0.5123 | 0.5123 |
| B3 | 9.000 | 0.0000 | 0.4544 | 0.4544 |
| B4 | 12.000 | 0.0000 | 0.2681 | 0.2681 |
| T0 | 0.000 | 1.8750 | 0.7373 | 2.6123 |
| T1 | 3.000 | 3.7500 | 1.2522 | 5.0022 |
| T2 | 6.000 | 3.7500 | 1.1943 | 4.9443 |
| T3 | 9.000 | 3.7500 | 1.2522 | 5.0022 |
| T4 | 12.000 | 1.8750 | 0.7373 | 2.6123 |
| Sum | - | 15.0000 | 7.1305 | 22.1305 |

For downward joint load magnitudes F<sub>j</sub> and station coordinates x<sub>j</sub>, we have the following equations from static equilibrium: 

<p style="text-align:center;"><strong>Σ F<sub>x</sub> = A<sub>x</sub> = 0</strong></p>
<p style="text-align:center;"><strong>Σ F<sub>y</sub> = A<sub>y</sub> + B<sub>y</sub> − Σ F<sub>j</sub> = 0</strong></p>
<p style="text-align:center;"><strong>Σ M<sub>B0</sub> = B<sub>y</sub>L − Σ F<sub>j</sub>x<sub>j</sub> = 0</strong></p>
<p style="text-align:center;"><strong>B<sub>y</sub> = Σ F<sub>j</sub>x<sub>j</sub>/L; &nbsp; A<sub>y</sub> = Σ F<sub>j</sub> − B<sub>y</sub></strong></p>



Taking moments about B0 gives Bᵧ × 12 = Σ Fⱼxⱼ, where Fⱼ is the total downward load at joint j. The horizontal reaction is zero because there is no horizontal applied load. By symmetry, the vertical reactions are equal: Aᵧ = Bᵧ = 11.065257 kN. The four vertical reactions together equal 44.261026 kN, which is also the total applied load on the bridge.

## 5. Complete member-force analysis

The axial forces are calculated from horizontal and vertical equilibrium at each joint (ΣFx = 0 and ΣFy = 0). A member connecting joints a and b contributes N(b − a)/L at joint a and the opposite force at b. Positive N denotes tension. The 20 equations for the 17 member forces and three support reactions form the system of (linear) equations Qf = −p. A planar stiffness calculation provides a separate numerical check. The same stiffness method is used for the indeterminate X-braced alternatives.

For a longitudinal member i between joints j and k, its direction cosines measured from j are

<p style="text-align:center;"><strong>c<sub>ij</sub> = (x<sub>k</sub> − x<sub>j</sub>)/L<sub>i</sub>; &nbsp; s<sub>ij</sub> = (z<sub>k</sub> − z<sub>j</sub>)/L<sub>i</sub></strong></p>
<p style="text-align:center;"><strong>Σ<sub>i</sub> N<sub>i</sub>c<sub>ij</sub> + R<sub>jx</sub> = 0</strong></p>
<p style="text-align:center;"><strong>Σ<sub>i</sub> N<sub>i</sub>s<sub>ij</sub> + R<sub>jz</sub> − F<sub>j</sub> = 0</strong></p>
<p style="text-align:center;"><strong>Qf = −p</strong></p>

The sums are over longitudinal members meeting the joint. Displacement compatibility is also required in the case of X-braced alternatives. With B<sub>f</sub>  the axial extension matrix restricted to free degrees of freedom, the stiffness formulation is thus given by The stiffness formulation is thus given by

<p style="text-align:center;"><strong>K<sub>ff</sub> = B<sub>f</sub><sup>T</sup> diag(EA<sub>i</sub>/L<sub>i</sub>) B<sub>f</sub></strong></p>
<p style="text-align:center;"><strong>K<sub>ff</sub>u<sub>f</sub> = p<sub>f</sub>; &nbsp; N = diag(EA<sub>i</sub>/L<sub>i</sub>) B<sub>f</sub>u<sub>f</sub></strong></p>

For the final Pratt truss, equilibrium alone determines the member forces.

![Joint free-body diagrams at B0 and T0]({{ '/assets/images/truss-bridge/joint-fbd.png' | relative_url }})

*FBDs for joints B0 (left) and T0 (right); forces in kN.*

**Joint B0**

<p style="text-align:center;"><strong>N<sub>01</sub> = 0; &nbsp; A<sub>y</sub> − D<sub>B0</sub> + N<sub>13</sub> = 0</strong></p>
<p style="text-align:center;"><strong>N<sub>13</sub> = 0.268062 − 11.065257 = −10.797195 kN</strong></p>

| Force | Fx (kN) | Fy (kN) |
|---|---|---|
| M01 | +0.0000 | +0.0000 |
| M13 | -0.0000 | -10.7972 |
| Support reaction | +0.0000 | +11.0653 |
| Pedestrian | 0 | -0.0000 |
| Dead | 0 | -0.2681 |
| Sum | +0.0000000 | +0.0000000 |

**Joint T0**

<p style="text-align:center;"><strong>−N<sub>13</sub> − N<sub>03</sub> sin θ − F<sub>T0</sub> = 0</strong></p>
<p style="text-align:center;"><strong>N<sub>03</sub> = (10.797195 − 2.612270)/sin θ = +14.756 kN</strong></p>
<p style="text-align:center;"><strong>N<sub>02</sub> + N<sub>03</sub> cos θ = 0; &nbsp; N<sub>02</sub> = −12.277 kN</strong></p>

| Force | Fx (kN) | Fy (kN) |
|---|---|---|
| M02 | -12.2774 | -0.0000 |
| M03 | +12.2774 | -8.1849 |
| M13 | -0.0000 | +10.7972 |
| Support reaction | +0.0000 | +0.0000 |
| Pedestrian | 0 | -1.8750 |
| Dead | 0 | -0.7373 |
| Sum | +0.0000000 | -0.0000000 |

![Axial force distribution]({{ '/assets/images/truss-bridge/member-forces.png' | relative_url }})

*Member forces (in kN) under pedestrian load and self-weight; positive values (colored in blue) denote tension; negative values (colored in red) denote compression; zero forces are colored in grey.*

| ID | End joints | L (m) | HSS (in) | N (kN) | Stress (MPa) | FS | Mass (kg) |
|---|---|---|---|---|---|---|---|
| M01 | B0–B1 | 3.000 | 1-1/2×1-1/2×1/8 | +0.000 | +0.00 | — (zero force) | 9.822 |
| M02 | T0–T1 | 3.000 | 2×2×1/8 | -12.277 | -22.65 | 3.169 | 13.617 |
| M03 | T0–B1 | 3.606 | 1-1/2×1-1/2×1/8 | +14.756 | +37.62 | 9.171 | 11.804 |
| M04 | B1–B2 | 3.000 | 1-1/2×1-1/2×1/8 | +12.277 | +31.30 | 11.023 | 9.822 |
| M05 | T1–T2 | 3.000 | 2×2×1/8 | -16.370 | -30.21 | 2.377 | 13.617 |
| M06 | T1–B2 | 3.606 | 1-1/2×1-1/2×1/8 | +4.919 | +12.54 | 27.514 | 11.804 |
| M07 | B2–B3 | 3.000 | 1-1/2×1-1/2×1/8 | +12.277 | +31.30 | 11.023 | 9.822 |
| M08 | T2–T3 | 3.000 | 2×2×1/8 | -16.370 | -30.21 | 2.377 | 13.617 |
| M09 | B2–T3 | 3.606 | 1-1/2×1-1/2×1/8 | +4.919 | +12.54 | 27.514 | 11.804 |
| M10 | B3–B4 | 3.000 | 1-1/2×1-1/2×1/8 | +0.000 | +0.00 | — (zero force) | 9.822 |
| M11 | T3–T4 | 3.000 | 2×2×1/8 | -12.277 | -22.65 | 3.169 | 13.617 |
| M12 | B3–T4 | 3.606 | 1-1/2×1-1/2×1/8 | +14.756 | +37.62 | 9.171 | 11.804 |
| M13 | B0–T0 | 2.000 | 1-1/2×1-1/2×1/8 | -10.797 | -27.53 | 3.137 | 6.548 |
| M14 | B1–T1 | 2.000 | 1-1/2×1-1/2×1/8 | -7.731 | -19.71 | 4.381 | 6.548 |
| M15 | B2–T2 | 2.000 | 1-1/2×1-1/2×1/8 | -4.944 | -12.60 | 6.849 | 6.548 |
| M16 | B3–T3 | 2.000 | 1-1/2×1-1/2×1/8 | -7.731 | -19.71 | 4.381 | 6.548 |
| M17 | B4–T4 | 2.000 | 1-1/2×1-1/2×1/8 | -10.797 | -27.53 | 3.137 | 6.548 |

The two outer diagonals carry the largest tensile force, 14.756 kN. The two central top-chord members carry the largest compression, 16.370 kN. Members M01 and M10 have zero axial force in this particular load case but remain part of the structure. The maximum computed joint-equilibrium residual is 1.82 × 10⁻¹² N. The other longitudinal truss has identical forces. Full results: [member table]({{ '/assets/files/truss-bridge/members.csv' | relative_url }}) and [node table]({{ '/assets/files/truss-bridge/nodes.csv' | relative_url }}).

## 6. Material and cross-section selection with stress analysis

The ASTM A500 Grade C was selected as the material for the structure. The Young's Modulus (E) of the material is 200 GPa, and the Yield Stress (Fy) is 345 MPa. Square HSS sections have the same flexural stiffness about each of the two principal axes and are thus convenient to use for members in axial compression. Rectangular HSS are used for the floor beams with the larger dimension vertical in order to increase the bending stiffness. The section areas and moments of inertia are taken from public reproduction of the tables in the AISC v16. The A500 wall-thickness convention of 0.93 times nominal thickness is already included in the design properties. The conversion factor 0.45359237/0.3048 is used to convert nominal weights (lb/ft to kg/m). Number of sections in the candidate library = 19.


![Selected HSS cross-sections]({{ '/assets/images/truss-bridge/section-details.png' | relative_url }})

*HSS dimensions and wall thicknesses.*

### Axial strength and buckling

The standard section table provides the design area A and the principal moments of inertia I<sub>x</sub> and I<sub>y</sub>. The following equations are used to each longitudinal member:

<p style="text-align:center;"><strong>σ<sub>i</sub> = N<sub>i</sub>/A<sub>i</sub>; &nbsp; I<sub>min</sub> = min(I<sub>x</sub>, I<sub>y</sub>); &nbsp; r<sub>min</sub> = √(I<sub>min</sub>/A)</strong></p>
<p style="text-align:center;"><strong>P<sub>y</sub> = F<sub>y</sub>A; &nbsp; FS<sub>tension</sub> = P<sub>y</sub>/|N|</strong></p>
<p style="text-align:center;"><strong>P<sub>E</sub> = π²EI<sub>min</sub>/(KL)²; &nbsp; F<sub>e</sub> = P<sub>E</sub>/A</strong></p>
<p style="text-align:center;"><strong>F<sub>cr</sub> = 0.658<sup>F<sub>y</sub>/F<sub>e</sub></sup> F<sub>y</sub> &nbsp; if F<sub>y</sub>/F<sub>e</sub> ≤ 2.25</strong></p>
<p style="text-align:center;"><strong>F<sub>cr</sub> = 0.877F<sub>e</sub> &nbsp; otherwise</strong></p>
<p style="text-align:center;"><strong>P<sub>n</sub> = F<sub>cr</sub>A; &nbsp; FS<sub>compression</sub> = P<sub>n</sub>/|N|</strong></p>

The effective length factor K = 1 assumes pin-ended members with adequate restraint at the panel points. 

For diagonal M03, A = 392.257 mm² and N = 14.756 kN, so σ = 14,755.58/392.257 = 37.62 MPa and FS = 345/37.62 = 9.171. This member is in tension under the specified load.

The section search checks the HSS wall width-to-thickness ratio less than or equal to 1.40√(E/F<sub>y</sub>) and the compression slenderness KL/r less than or equal to 200, and all the longitudinal member length-to-radius ratios less than or equal to 300. The approximate flat width of the wall screen is b = max(H, B<sub>HSS</sub>) − 3t<sub>design</sub>; The ratio to be tested is b/t<sub>design</sub> ≤ 1.40√(E/F<sub>y</sub>). In this case H and B<sub>HSS</sub> are the outside section dimensions.

M05 and M08 are the critical members of the central top chords. For M05, the chosen HSS 2x2x1/8 possesses an area A of 541.93 mm2 and an area moment of inertia Imin of 202,288 mm4. The force of compression was found to be 16.370 kN, and the compressive stress is found to be 30.206 MPa. With L = 3.000 m, Fe = 81.868 MPa and Fcr = 71.798 MPa. The nominal compression capacity is 38.910 kN and hence FS = 38.910/16.370 =**2.377**. Buckling controls the design instead of yielding.

### Floor beam and deck bending

For a floor beam at station j with span B, the line load includes pedestrian pressure, deck weight and the beam's own weight. The expressions below use N and m.

<p style="text-align:center;"><strong>w<sub>b,j</sub> = (p + ρ<sub>d</sub>gt<sub>d</sub>)ℓ<sub>j</sub> + λ<sub>b</sub>g</strong></p>
<p style="text-align:center;"><strong>M<sub>max</sub> = w<sub>b,j</sub>B²/8; &nbsp; V<sub>max</sub> = w<sub>b,j</sub>B/2</strong></p>
<p style="text-align:center;"><strong>σ<sub>b</sub> = M<sub>max</sub>c/I; &nbsp; τ<sub>b</sub> ≈ V<sub>max</sub>/A<sub>web</sub></strong></p>
<p style="text-align:center;"><strong>A<sub>web</sub> ≈ 2t<sub>design</sub>(H − 2t<sub>design</sub>); &nbsp; c = H/2</strong></p>
<p style="text-align:center;"><strong>FS<sub>beam</sub> = min(F<sub>y</sub>/|σ<sub>b</sub>|, 0.6F<sub>y</sub>/|τ<sub>b</sub>|)</strong></p>

H is the outer depth of the rectangular HSS. For the interior beam the value of w is calculated as w = (1.250+ 0.24525) x 3 + 7.0688 x 9.81 /1000 = 4.5551 kN/m.

The interior floor beam is assumed to span 2 m and is simply supported with the acting load (including the pedestrian load and the weight of the timber and beam) of 4.555 kN/m throughout. From Mmax=wL²/8 and Vmax=wL/2 we have Mmax=2.278kN·m and Vmax=4.555kN. The value of the bending stress is 104.894 MPa, and the value of the approximate web shear stress is 8.060 MPa. Min. nom. strength ratio = 3.289.

The corresponding equations for a deck strip of width b<sub>d</sub> = 1 m and span a are

<p style="text-align:center;"><strong>w<sub>d</sub> = (p + ρ<sub>d</sub>gt<sub>d</sub>)b<sub>d</sub></strong></p>
<p style="text-align:center;"><strong>I<sub>d</sub> = b<sub>d</sub>t<sub>d</sub>³/12; &nbsp; S<sub>d</sub> = b<sub>d</sub>t<sub>d</sub>²/6</strong></p>
<p style="text-align:center;"><strong>σ<sub>d</sub> = w<sub>d</sub>a²/(8S<sub>d</sub>); &nbsp; τ<sub>d</sub> = 1.5(w<sub>d</sub>a/2)/(b<sub>d</sub>t<sub>d</sub>)</strong></p>
<p style="text-align:center;"><strong>FS<sub>deck</sub> = min(f<sub>b</sub>/|σ<sub>d</sub>|, f<sub>v</sub>/|τ<sub>d</sub>|)</strong></p>


A strip of timber deck, 1 m wide and 50 mm thick, spanning 3 m between floor beams is considered. Reference values for C24 are E = 11 GPa, bending strength = 24 MPa and shear strength = 4 MPa. We assume a value of density of 500 kg/m³. The bending and shear stresses are 4.037 MPa and 0.067 MPa. The minimum nominal strength ratio is 5.945. Both beams and decks can be considered as a simple flexural and shear check.

## 7. Vertical deflection calculation

Every real axial force produces an extension or shortening ΔL<sub>i</sub> = N<sub>i</sub>L<sub>i</sub>/(EA<sub>i</sub>). In order to find vertical displacement at joint j, remove all the actual loads and apply downward a unit force at j.  The virtual force ratio n<sub>ij</sub> is defined as the resulting member force divided by the applied unit force. The unit-load equation is


<p style="text-align:center;"><strong>δ<sub>j</sub> = Σ<sub>i</sub> n<sub>ij</sub>ΔL<sub>i</sub> = Σ<sub>i</sub> N<sub>i</sub>n<sub>ij</sub>L<sub>i</sub>/(EA<sub>i</sub>)</strong></p>

![Virtual load at midspan]({{ '/assets/images/truss-bridge/unit-load-midspan.png' | relative_url }})

*Virtual loading at T2. Actual pedestrian loads and self-weight are removed for this calculation.*

For example, the contribution of M03 to the displacement of T2, using N, mm and MPa, is

<p style="text-align:center;"><strong>δ<sub>03,T2</sub> = 14,755.58 × 0.901388 × 3,605.55/(200,000 × 392.257) = 0.61128 mm</strong></p>

The table below gives all 17 terms. A positive sum denotes downward displacement.

| Member | Real N (kN) | Virtual n | L (m) | A (mm²) | Term (mm) |
|---|---|---|---|---|---|
| M01 | +0.000 | +0.000000 | 3.000 | 392.3 | +0.00000 |
| M02 | -12.277 | -0.750000 | 3.000 | 541.9 | +0.25487 |
| M03 | +14.756 | +0.901388 | 3.606 | 392.3 | +0.61128 |
| M04 | +12.277 | +0.750000 | 3.000 | 392.3 | +0.35212 |
| M05 | -16.370 | -1.500000 | 3.000 | 541.9 | +0.67964 |
| M06 | +4.919 | +0.901388 | 3.606 | 392.3 | +0.20376 |
| M07 | +12.277 | +0.750000 | 3.000 | 392.3 | +0.35212 |
| M08 | -16.370 | -1.500000 | 3.000 | 541.9 | +0.67964 |
| M09 | +4.919 | +0.901388 | 3.606 | 392.3 | +0.20376 |
| M10 | +0.000 | +0.000000 | 3.000 | 392.3 | +0.00000 |
| M11 | -12.277 | -0.750000 | 3.000 | 541.9 | +0.25487 |
| M12 | +14.756 | +0.901388 | 3.606 | 392.3 | +0.61128 |
| M13 | -10.797 | -0.500000 | 2.000 | 392.3 | +0.13763 |
| M14 | -7.731 | -0.500000 | 2.000 | 392.3 | +0.09854 |
| M15 | -4.944 | -1.000000 | 2.000 | 392.3 | +0.12605 |
| M16 | -7.731 | -0.500000 | 2.000 | 392.3 | +0.09854 |
| M17 | -10.797 | -0.500000 | 2.000 | 392.3 | +0.13763 |
| Sum | — | — | — | — | 4.80171 |

![Vertical nodal deflections]({{ '/assets/images/truss-bridge/deflection.png' | relative_url }})

*Vertical displacement of the top and bottom joints. [All plots were generated using Python.]*

The maximum displacement of the truss in the downwards direction is found to be 4.802 mm at T2. The results of the independent stiffness calculation agree up to numerical roundoff. The maximum bending deflection for the simply supported floor beams and deck strips under uniform load is

<p style="text-align:center;"><strong>δ<sub>beam</sub> = 5w<sub>b</sub>B⁴/(384E<sub>steel</sub>I<sub>b</sub>)</strong></p>
<p style="text-align:center;"><strong>δ<sub>deck</sub> = 5w<sub>d</sub>a⁴/(384E<sub>deck</sub>I<sub>d</sub>)</strong></p>
<p style="text-align:center;"><strong>δ<sub>bound</sub> = max|δ<sub>truss</sub>| + max δ<sub>beam</sub> + δ<sub>deck</sub></strong></p>

The interior beam gives 4.302 mm. The deck strip has w<sub>d</sub> = 1.49525 kN/m and I<sub>d</sub> = 1.04167 × 10⁻⁵ m⁴, giving 13.763 mm. The sum of these maxima and the truss displacement is **22.867 mm**, below 25 mm. This is a conservative estimate for the simplified truss-and-beam model; connection flexibility and lateral deformation are not included.

## 8. Total structural mass calculation

For member group k, q<sub>k</sub> is the quantity in the entire bridge, λ<sub>k</sub> the nominal HSS unit mass and L<sub>k</sub> the centerline length.

<p style="text-align:center;"><strong>M<sub>steel</sub> = Σ<sub>k</sub> q<sub>k</sub>λ<sub>k</sub>L<sub>k</sub></strong></p>
<p style="text-align:center;"><strong>M<sub>deck</sub> = ρ<sub>d</sub>LBt<sub>d</sub></strong></p>
<p style="text-align:center;"><strong>M<sub>total</sub> = M<sub>steel</sub> + M<sub>deck</sub>; &nbsp; W<sub>total</sub> = gM<sub>total</sub></strong></p>


The mass of the bridge is computed by multiplying the nominal mass of the selected HSS per meter by the length and the quantity of each. Also in the schedule are the two longitudinal trusses as well as the floor beams, bottom ties, and transverse bracing. The bracing is counted in the dead load, but it is out of the plane calculation for lateral strength.

| Member group | Standard HSS (in) | Width × depth × wall (mm) | Qty | Length (m) | λ (kg/m) | Mass (kg) | A (mm²) | Imin (mm⁴) |
|---|---|---|---|---|---|---|---|---|
| bottom chord | HSS 1-1/2×1-1/2×1/8 | 38.10 × 38.10 × 3.175 | 8 | 3.000 | 3.2740 | 78.58 | 392.3 | 78252 |
| top chord | HSS 2×2×1/8 | 50.80 × 50.80 × 3.175 | 8 | 3.000 | 4.5389 | 108.93 | 541.9 | 202288 |
| vertical | HSS 1-1/2×1-1/2×1/8 | 38.10 × 38.10 × 3.175 | 10 | 2.000 | 3.2740 | 65.48 | 392.3 | 78252 |
| side diagonal | HSS 1-1/2×1-1/2×1/8 | 38.10 × 38.10 × 3.175 | 8 | 3.606 | 3.2740 | 94.44 | 392.3 | 78252 |
| floor beam | HSS 4×2×1/8 | 50.80 × 101.60 × 3.175 | 5 | 2.000 | 7.0688 | 70.69 | 838.7 | 374192 |
| bottom tie | HSS 2×2×1/8 | 50.80 × 50.80 × 3.175 | 5 | 2.000 | 4.5389 | 45.39 | 541.9 | 202288 |
| plan brace | HSS 2×2×1/8 | 50.80 × 50.80 × 3.175 | 16 | 3.606 | 4.5389 | 261.84 | 541.9 | 202288 |
| cross brace | HSS 2×2×1/8 | 50.80 × 50.80 × 3.175 | 10 | 2.828 | 4.5389 | 128.38 | 541.9 | 202288 |

For example, the eight top-chord members weigh 8 × 3.000 × 4.5389 = 108.934 kg. Applying the same calculation to every steel member gives a subtotal of 853.723 kg. The deck weighs 12 × 2 × 0.050 × 500 = 600.000 kg. The total modeled mass is **1,453.723 kg**, corresponding to a dead load of **14.261026 kN** at g = 9.81 m/s². This agrees with Section 4: 2ΣD<sub>j</sub> = 2 × 7.130513 = 14.261026 kN.

The transverse ties and braces use HSS 2×2×1/8. There are two plan diagonals per panel at both the top and bottom levels, plus two cross-frame diagonals at each station. The plan diagonal length is √(3² + 2²) = 3.606 m and the cross-frame diagonal length is √(2² + 2²) = 2.828 m. Crossings are not additional joints. Individual lengths, masses and endpoints are listed in the [auxiliary-member schedule]({{ '/assets/files/truss-bridge/auxiliary-members.csv' | relative_url }}).

## 9. Comparison of design iterations

In the first design, the main section is uniform and fairly heavy. In the following trials the truss type is varied, along with the number of panels (4, 6 or 8), the depth (2, 2.5 or 3 m), the thickness of the deck (40, 50 or 60 mm) as well as the HSS sizes. The sizes of the auxiliary braces are assumed to be fixed. The same section is used for both diagonals in the X-braced panels. Starting with a heavy group of sections that is feasible, the search tests less heavy sections one group at a time. Every change is followed by recalculation of the dead loads, forces and deflections. A minimum factor of safety (FS) of 2.2 is used for screening purposes in order to provide a margin over the required FS of 2.0. Candidates which do not have a feasible start combination are ignored. Hence, this is a discrete local search, not an exhaustive optimization.

For each trial, the acceptance conditions are

<p style="text-align:center;"><strong>FS<sub>min, checked</sub> = min(FS<sub>truss,i</sub>, FS<sub>beam,j</sub>, FS<sub>deck</sub>) ≥ 2.2</strong></p>
<p style="text-align:center;"><strong>δ<sub>bound</sub> ≤ 25 mm; &nbsp; M<sub>trial</sub> &lt; M<sub>current</sub></strong></p>

Wall and member slenderness screens shall also be passed. The calculation of the mass of each section, the joint load, and the member force and displacement is recomputed at the change of every section. The 2.2 screening threshold is assumed to be a design margin and is not an additional course requirement.

![Mass comparison by truss type]({{ '/assets/images/truss-bridge/design-iterations.png' | relative_url }})

*Lowest-mass feasible candidate found for each truss type. [Histograms were generated using Python.]*

| Candidate | Panels | Depth (m) | Deck (mm) | Mass (kg) | Min. checked FS | Deflection (mm) |
|---|---|---|---|---|---|---|
| Baseline | 6 | 2.5 | 50 | 3047.01 | 8.964 | 5.561 |
| Pratt-4-2 | 4 | 2 | 50 | 1453.72 | 2.377 | 22.867 |
| Pratt-4-2.5 | 4 | 2.5 | 50 | 1526.13 | 2.486 | 21.621 |
| Pratt-4-3 | 4 | 3 | 50 | 1619.30 | 3.289 | 20.794 |
| Pratt-6-2 | 6 | 2 | 40 | 1502.58 | 2.567 | 15.331 |
| Pratt-6-2.5 | 6 | 2.5 | 40 | 1577.62 | 2.451 | 14.690 |
| Pratt-6-3 | 6 | 3 | 40 | 1651.46 | 2.983 | 14.220 |
| Pratt-8-2 | 8 | 2 | 40 | 1666.34 | 2.979 | 11.246 |
| Pratt-8-2.5 | 8 | 2.5 | 40 | 1804.30 | 2.331 | 10.086 |
| Pratt-8-3 | 8 | 3 | 40 | 1901.81 | 3.272 | 9.721 |
| Howe-4-2 | 4 | 2 | 50 | 1526.70 | 3.118 | 22.242 |
| Howe-4-2.5 | 4 | 2.5 | 50 | 1573.91 | 3.289 | 20.986 |
| Howe-4-3 | 4 | 3 | 50 | 1662.24 | 3.289 | 20.303 |
| Howe-6-2 | 6 | 2 | 40 | 1515.52 | 2.294 | 15.142 |
| Howe-6-2.5 | 6 | 2.5 | 40 | 1582.47 | 2.830 | 14.010 |
| Howe-6-3 | 6 | 3 | 40 | 1706.19 | 2.342 | 13.386 |
| Howe-8-2 | 8 | 2 | 40 | 1716.93 | 3.646 | 10.469 |
| Howe-8-2.5 | 8 | 2.5 | 40 | 1807.06 | 3.430 | 9.427 |
| Howe-8-3 | 8 | 3 | 40 | 1969.69 | 2.623 | 8.838 |
| X-4-2 | 4 | 2 | 50 | 1621.13 | 2.543 | 21.310 |
| X-4-2.5 | 4 | 2.5 | 50 | 1755.23 | 3.152 | 20.266 |
| X-4-3 | 4 | 3 | 50 | 1859.23 | 3.289 | 19.725 |
| X-6-2 | 6 | 2 | 40 | 1699.57 | 2.578 | 14.073 |
| X-6-2.5 | 6 | 2.5 | 40 | 1756.85 | 2.627 | 13.375 |
| X-6-3 | 6 | 3 | 40 | 1902.57 | 3.063 | 12.789 |
| X-8-2 | 8 | 2 | 40 | 1797.29 | 2.773 | 9.862 |
| X-8-2.5 | 8 | 2.5 | 40 | 2018.79 | 4.206 | 8.648 |
| X-8-3 | 8 | 3 | 40 | 2213.27 | 3.902 | 8.067 |

The mass reduction relative to the baseline is

<p style="text-align:center;"><strong>η = 100(M<sub>baseline</sub> − M<sub>selected</sub>)/M<sub>baseline</sub></strong></p>
<p style="text-align:center;"><strong>η = 100(3047.01 − 1453.72)/3047.01 = 52.29%</strong></p>


The final four-panel Pratt design was found to be 52.29% lighter than that of the first-order baseline. A reduced number of panels requires fewer verticals and braces, but necessitates a thicker deck in order to span the increased distance from floor beam to floor beam. The selected design has the lowest mass among all the designs being considered. The X-braced alternatives are stiffer than the selected design in some cases, but the additional diagonal members increase the total mass.  This is the lightest feasible Pratt candidate found in this search.

## 10. Final design drawing and engineering recommendations

![Final side elevation with dimensions, individual member IDs, material section sizes and pin/roller supports.]({{ '/assets/images/truss-bridge/final-elevation.png' | relative_url }})

*Final design: longitudinal side elevation (one of the two identical trusses) with dimensions, individual member IDs, material section sizes and pin/roller supports.*

The four-panel Pratt truss had the lowest weight among the designs considered while satisfying the prescribed strength and deflection requirements in the planar model. The central part of the top chord is governing for the safety factor. The deck bending is responsible for the most part of estimated vertical displacement.

More stiffness is achieved by the six-panel Pratt, which is still reasonable: it weighs 1,502.58 kg, only 48.86 kg more, and it reduces the total of the deflection estimates from 22.867 down to 15.331 mm. The four-panel design results in a deflection margin of only 2.133 mm (25 − 22.867). The checked safety-factor margin is 2.377 - 2.0 = 0.377.

The results are applicable in the case of symmetric gravitational load. Work would need to be done on lateral stability, connections, the finished clear width, guardrails and other construction details before this design could be used for an actual bridge.

### References and calculation files

- [AISC Shapes Database v16.0](https://www.aisc.org/aisc/publications/steel-construction-manual/shapes-database-v160/), official database landing page. Numerical section properties were taken from public reproductions of the database: [BuildRefs HSS table](https://buildrefs.com/sections/american/aisc/hss-tubes/) (nominal weights, areas, major-axis I) and [RodX HSS table](https://rodxcalc.com/section-builder/aisc-hss-rectangular/) (minor-axis I for rectangular sections).
- [Steel Tube Institute: ASTM A500](https://steeltubeinstitute.org/resources/astm-a500/) — material and design wall thickness convention.
- [AISC compression design example E.9](https://www.shitaoshi.web.illinois.edu/resources/aisc-de/E.09-rect-hss-compression.html) — compression equations and wall slenderness screen.
- [Structural Design Essentials: timber material characteristics](https://teachbooks.io/Structural_Design_Essentials/main/basics/timber/material_characteristics_timber.html) — reference C24 properties; density is a separate assumed input.

Files: [analysis script]({{ '/assets/files/truss-bridge/analysis.py' | relative_url }}), [section catalog with published nominal weights and design properties]({{ '/assets/files/truss-bridge/hss-catalog.csv' | relative_url }}), [bill of materials]({{ '/assets/files/truss-bridge/bill-of-materials.csv' | relative_url }}), [floor beam checks]({{ '/assets/files/truss-bridge/floor-beams.csv' | relative_url }}), [full comparison data]({{ '/assets/files/truss-bridge/iterations.csv' | relative_url }}), [PowerPoint source file for all drawings]({{ '/assets/images/truss-bridge/engrd2020-figures.pptx' | relative_url }}).


