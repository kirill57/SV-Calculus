# Enrichment map

Each topic below has one home, so the book never tells the same story twice. Topics were chosen for beauty, for a short honest calculation at the student's current level, and for the connection they open. "Aside" means a collapsible aside, "Example" a new worked example. Numbers were checked by computer before the map was written.

**Fig** marks topics where a figure carries the idea.

## Chapter 1

- **1.1 Aside. Two photographs and a speeding ticket.** Two cameras 10 miles apart stamp a car 8 minutes apart: average 75 mph. Can the pair prove that the car exceeded 70 at some moment? Leave it as a puzzle with the reasoning a student can give now; the Mean Value Theorem in Section 6.3 settles it.
- **1.2 Aside. A rope around the Earth.** C = 2πr has constant slope 2π, so r changes by 1/(2π) meter for each meter of rope. Adding 1 meter lifts the rope about 16 cm all the way around, for the Earth or a tennis ball.
- **1.3 Aside. The fly between two trains.** Trains 100 km apart approach at 50 km/h each; a fly shuttles between them at 75 km/h. Total distance is speed times time, 75 km. Contrast total distance with displacement; note that the infinite list of legs returns as a series in Section 15.2.
- **1.4 Aside. Galileo's odd numbers. (Fig)** Distances fallen in successive equal times are in ratio 1:3:5:7, and the totals are squares (*Two New Sciences*, 1638). Nested L-shapes show 1+3+5+7 = 16.
- **1.4 Aside. The sequence that is its own difference.** For 1, 2, 4, 8, 16, ... the differences are 1, 2, 4, 8, ... A finite ancestor of the exponential function met in Section 5.6. Telescoping gives 1+2+4+...+2^(n-1) = 2^n - 1.
- **1.5 Aside. Zeno's walk to the wall.** Halve the remaining distance again and again. After n steps the remainder is 1/2^n, and the distance covered is 1 - 1/2^n. Equal speeds make the times halve as well, so the total time is finite.
- **1.6 Aside. What a sine button can do with multiplication and addition.** x - x³/6 + x⁵/120 at x = 0.5 gives 0.479427 against sin 0.5 = 0.479426 (radians). A look ahead to Chapter 16.
- **1.7 Aside. The machine that only added.** Babbage's Difference Engine tabulated polynomials by addition alone, because second differences of a quadratic are constant. Work the table for x² + x + 41, a polynomial Babbage used in demonstrations.

## Chapter 2

- **2.1 Aside. Twenty questions on the number line.** Each yes/no question halves an interval; twenty questions locate a point of [0,1] within one part in 2^20, about a millionth. Binary digits are the record of the answers.
- **2.2 Aside. The square root of two in your printer. (Fig optional)** A sheet that keeps its shape when folded in half has sides in ratio x = 2/x, so x = √2. This is the A-series: A4 is 210 by 297 mm.
- **2.2 Aside. Cantor's dust. (Fig)** Remove the open middle third repeatedly. The remaining length (2/3)^n tends to 0, yet the endpoints 0, 1, 1/3, 2/3, 1/9, ... all survive, and so do points such as 1/4 that are never endpoints.
- **2.3 Aside. A simple rule that nobody fully understands.** The Collatz function: n/2 for even n, 3n+1 for odd n. Follow 7 to 1. Whether every start reaches 1 is unsolved; computers have checked every start up to 2^68, about 3 × 10^20.
- **2.4 Aside. There is only one parabola.** Zooming y = x² by a factor k gives y = x²/k, so every y = ax² is a scaled copy of every other. All circles are similar, all parabolas are similar; ellipses come in different shapes.
- **2.5 Aside. A function that comes home after three trips.** For f(x) = 1/(1-x), f(f(x)) = (x-1)/x and f(f(f(x))) = x for x ≠ 0, 1. Follow x = 2: 2, -1, 1/2, 2.
- **2.6 Aside. The piano is an exponential function.** Twelve equal frequency ratios make an octave, so each semitone multiplies frequency by 2^(1/12). Seven semitones give 2^(7/12) ≈ 1.4983, very close to the pure fifth 3/2. Explain why no whole number of pure fifths equals a whole number of octaves (3^m = 2^n is impossible).
- **2.6 Aside. Why so many numbers begin with 1.** Benford's law: leading digit d has proportion log10(1 + 1/d) in data spread over many scales, about 30.1 percent for d = 1. Use the powers of 2 as the test case, and show that the nine proportions sum to 1 by telescoping.
- **2.7 Aside. Folding paper to the Moon.** Thickness 0.1 mm doubled 42 times is about 440,000 km; the Moon is about 384,000 km away.
- **2.7 Aside. Why giants need thick bones.** Galileo's square-cube law: scale by k and weight grows like k³ while bone cross-section grows like k². Stress grows like k. The same ratio explains why an ant survives a long fall.
- **2.8 Aside. 1, 2, 4, 8, 16, ... 31. (Fig)** Join n points on a circle in general position and count regions: 1, 2, 4, 8, 16, 31, 57. Five confirmations of 2^(n-1) and then a break. The true count is C(n,4) + C(n,2) + 1.

## Chapter 3

- **3.1 Aside. Archimedes corners π. (Fig)** Inscribed and circumscribed 96-gons give 3 10/71 < π < 3 1/7. With modern notation the half-perimeters are n sin(π/n) and n tan(π/n); for n = 96 they are 3.14103 and 3.14271.
- **3.2 Aside. Ghosts of departed quantities.** Berkeley's 1734 objection in *The Analyst*: h is nonzero when we divide and zero when we drop it. Show how the limit definition answers it for ((2+h)² - 4)/h.
- **3.3 Aside. The lap you can never make up.** Drive the first lap at 30 mph. With second lap at v, the two-lap average is 60v/(30+v), which approaches 60 and stays below it. To average 60 you would need the second lap to take zero time.
- **3.4 Aside. A limit is a game you can always win.** An opponent names ε, you answer δ. A proof is a winning strategy written as a formula. Play three rounds for lim (3x+1) at 2 = 7 with δ = ε/3, then show the game an opponent wins (sign function at 0 with ε = 1/2).
- **3.5 Aside. Continuous at exactly one point.** f(x) = x for rational x and 0 for irrational x. Squeeze at 0; elsewhere two kinds of nearby points disagree.
- **3.6 Aside. Opposite points on the equator with equal temperature.** g(θ) = T(θ) - T(θ+π) changes sign. The same idea steadies a wobbly four-legged table by turning it, a surprising application of the Intermediate Value Theorem.
- **3.6 Aside. One straight cut halves any pancake.** Slide a line of fixed direction across the pancake; the area on one side goes continuously from 0 to the total.
- **3.8 Aside. Rabbits, sunflowers, and the golden ratio.** Ratios of consecutive Fibonacci numbers satisfy r_{n+1} = 1 + 1/r_n. If the limit exists it solves φ = 1 + 1/φ, so φ = (1+√5)/2. Table of ratios; they alternate around φ.
- **3.8 Checkpoint idea.** √2, √(2+√2), √(2+√(2+√2)), ... increases, stays below 2, and converges to 2.

## Chapter 4

- **4.1 Aside. Reading the Keeling curve.** Rounded annual means of carbon dioxide at Mauna Loa: 317 ppm (1960), 326 (1970), 390 (2010), 414 (2020). Average rates 0.9 and 2.4 ppm per year. The rate itself has risen, which leads to second derivatives.
- **4.2 Aside. String art. (Fig)** The tangent to y = x² at x = a crosses the x-axis at a/2. So a tangent needs only a ruler, and a family of straight lines draws a parabola.
- **4.3 Aside. Two inventors, two notations.** Newton's dots and Leibniz's d; Leibniz published first (1684), Newton had developed his method in the 1660s. What each notation makes easy.
- **4.4** done; the model section.
- **4.5 Aside. One extra meter of rope. (Fig optional)** A 100 m rope fixed at both ends gains 1 m. Lifted at the middle it rises √(50.5² - 50²) ≈ 7.1 m. The height is about 10√s for half-slack s, whose graph has a vertical tangent at 0: near 0 the output is enormously sensitive.
- **4.5 Aside. Corners everywhere. (Fig)** Add tent functions at half size and double frequency: the blancmange (Takagi) curve. It is continuous, and it has a derivative at no point. Show the first three or four partial sums.
- **4.6 Aside. Pascal's triangle inside the power rule.** The second entry of row n is n, and that is where nx^(n-1) comes from.
- **4.6 Aside. A hidden aim in every cubic. (Fig)** For a cubic with three real roots, the tangent line above the midpoint of two roots passes through the third. Check with f(x) = x(x-2)(x-5): tangent at x = 1 is y = 5 - x, which hits zero at 5.
- **4.7 Aside. Why jumpers seem to hang.** A jumper spends half of the flight in the top quarter of its height: the fall through height H/4 takes half the time of the fall through H.
- **4.7 Aside. A hammer and a feather on the Moon.** Apollo 15, 1971, David Scott. With g ≈ 1.62 m/s², a drop from 1.6 m takes about 1.4 s; on Earth about 0.57 s.
- **4.8 Aside. Derivatives never skip a value.** A look ahead at Darboux's property: a derivative may be discontinuous, and yet it takes every value between any two of its values, so a jump like the sign function's is impossible for a derivative on an interval.

## Chapter 5

- **5.1 Aside. The derivative as a machine for coefficients.** On a + bx + cx² the derivative sends (a,b,c) to (b,2c,0). Three applications give zero. A first look at linear algebra.
- **5.2 Aside. The wrong product rule Leibniz tested.** In manuscripts of November 1675 Leibniz asked whether d(uv) equals du dv and rejected it by an example. Reproduce such a test with u = v = x.
- **5.2 Aside. Percent changes add.** (fg)'/(fg) = f'/f + g'/g. Output per worker growing 2 percent and workers growing 1 percent give output growing about 3 percent; quotients subtract.
- **5.3 Aside. The chain rule on a bicycle.** Chainring 48 teeth, cog 16 teeth, wheel circumference 2.1 m: rates multiply, 90 pedal turns per minute become 567 m/min, about 34 km/h.
- **5.4 Aside. Families that cross at right angles. (Fig)** Curves xy = c have slope -y/x and x² - y² = k have slope x/y. The product is -1. Electric field lines and equipotentials, contour lines and paths of steepest descent do this too.
- **5.4 Aside. Descartes's leaf. (Fig optional)** The folium x³ + y³ = 3xy, the curve Descartes proposed to Fermat as a tangent challenge in 1638. Find the slope at (3/2, 3/2) and the highest point of the loop at x = 2^(1/3). Skip if the section already works this curve; enrich that example instead.
- **5.5 Aside. The derivative of sine, seen from the center of a circle. (Fig)** A point at (cos t, sin t) moves at speed 1 along the circle. Its velocity is the position turned by a right angle, (-sin t, cos t). Both derivatives appear at once.
- **5.6 Aside. A million tries at a one-in-a-million chance.** The chance of no success is (1 - 1/n)^n → 1/e ≈ 0.368, so success comes with probability about 63 percent. The same 1/e appears for n = 6 dice rolls already as 0.335.
- **5.6 Checkpoint idea.** The tangent to y = e^x at x = a meets the x-axis at a - 1, for every a.
- **5.7 Aside. Three angles that make a straight line. (Fig)** arctan 1 + arctan 2 + arctan 3 = π. Use the tangent addition formula or a square grid.
- **5.8 Aside. An arch is a chain turned upside down.** Hooke's 1675 principle: a hanging chain is in pure tension, so its reflection stands in pure compression. The Gateway Arch in St. Louis follows a weighted relative of the catenary.
- **5.8 Aside. Square wheels, smooth ride.** A square wheel rolls with its axle level over a road of inverted catenary arcs. Give the statement, and the reason the length of cosh works: arc length of cosh from 0 to x is sinh x.
- **5.10 Checkpoint idea.** The 101st derivative of sin x; the nth derivative of xe^x.

## Chapter 6

- **6.1 Aside. One inequality that implies all averages.** e^x ≥ 1 + x by sign of the derivative. Pólya's argument: apply it with x_i/A - 1, multiply, and obtain the arithmetic-geometric mean inequality.
- **6.2 Aside. Which is larger, e^π or π^e?** f(x) = (ln x)/x has its maximum at e, so (ln π)/π < 1/e and π^e < e^π: 22.46 < 23.14. Works for any positive base other than e.
- **6.3 Aside. The ticket, proved.** Resolve the puzzle of Section 1.1: average 75 mph forces an instantaneous 75. Two time stamps are enough.
- **6.4 Aside. A president and a third derivative.** In 1972 President Nixon said that the rate of increase of inflation was decreasing. Prices, inflation, increase of inflation, decrease of that: a statement about a third derivative, as Hugo Rossi pointed out in the *Notices of the AMS* (1996).
- **6.5 Aside. Every cubic turns around its inflection point. (Fig optional)** Shift x³ + bx² + cx + d by its inflection point h = -b/3 and only odd powers remain, so the graph has half-turn symmetry.
- **6.6 Aside. The rule that was bought.** The Marquis de l'Hospital paid Johann Bernoulli a yearly sum for his discoveries; the rule appeared in the first calculus textbook, 1696.
- **6.6 Aside. How slowly the logarithm grows.** The observable universe holds about 10^80 atoms, and ln(10^80) ≈ 184. Compare ln x with x^0.01: the power wins eventually, far beyond ordinary numbers.
- **6.8** discovery problem from any of these if it fits.

## Chapter 7

- **7.1 Aside. The midpoint of a sliding ladder. (Fig)** The midpoint stays at distance L/2 from the corner, so it travels on a circle. Also: with the foot pulled at constant speed, the model gives the top a speed that grows without bound; a real ladder leaves the wall first.
- **7.2 Aside. The 37 percent rule.** To pick the best of many candidates seen in random order, reject the first fraction x and then take the first who beats them all. For large numbers the success probability is -x ln x, largest at x = 1/e, with value 1/e.
- **7.2 Example. Where to stand to see a painting.** Bottom edge a and top edge b above eye level: θ(x) = arctan(b/x) - arctan(a/x), largest at x = √(ab). Regiomontanus's problem, 1471. Use a = 1 m, b = 4 m, so x = 2 m.
- **7.3 Aside. Measuring the Earth with a stick.** Eratosthenes: shadow angle 7.2 degrees, 1/50 of a circle, 5000 stadia, so 250,000 stadia. Relative error in the angle passes directly to the circumference: 0.1 degree off is about 1.4 percent.
- **7.4 Aside. Newton's method on a clay tablet.** YBC 7289 (about 1800 to 1600 BCE) records √2 as 1;24,51,10 in base 60, which is 1.41421296. Averaging x and 2/x is Newton's method for x² - 2; from 3/2 it gives 17/12, then 577/408.
- **7.4 Aside. The square root that lit a video game.** The fast inverse square root made famous by Quake III Arena (1999) finishes with one Newton step y(3 - xy²)/2, free of division. Derive the step from f(y) = 1/y² - x.
- **7.5 Aside. Dating the Iceman.** About 53 percent of the original carbon-14 remained in Ötzi; half-life 5730 years gives about 5250 years.
- **7.5 Aside. The rule of 72.** Doubling time is ln 2/ln(1+r) ≈ 0.693/r. Why bankers use 72: it divides well and corrects for ordinary rates near 8 percent.
- **7.6 Aside. When the logistic model counts in steps. (Fig optional)** x_{n+1} = r x_n(1 - x_n): settles for r = 2.8, alternates between two values for r = 3.2, looks random for r = 4. A door to chaos (Robert May, 1976).
- **7.7 Aside. Why rainbows appear at 42 degrees. (Fig optional)** Light entering a raindrop, reflecting once, and leaving turns through D = π + 2α - 4β with sin α = (4/3) sin β. D is least at cos²α = (n² - 1)/3, α ≈ 59.4°, and light piles up 42° from the point opposite the Sun.
- **7.7 Aside. A dog that solves Snell's problem.** Tim Pennings timed his corgi Elvis running on sand and swimming (2003); the path was close to the time-minimizing one.

## Chapter 8

- **8.1 Aside. The first velocity graph. (Fig optional)** Around 1350 Nicole Oresme drew speed against time and read distance as area; the Merton scholars at Oxford had stated the mean speed theorem in the 1330s. Uniform acceleration from rest covers the same distance as constant travel at half the final speed.
- **8.2 Aside. Archimedes fills a parabola with triangles. (Fig)** Each new generation of triangles has one quarter of the previous area: 1 + 1/4 + 1/16 + ... The partial sums are 4/3 - (1/3)(1/4)^n. The parabolic segment is 4/3 of the first triangle.
- **8.3 Aside. A square made of cubes. (Fig optional)** 1³ + 2³ + ... + n³ = (1 + 2 + ... + n)². Check n = 4 and prove by telescoping: T_n² - T_{n-1}² = n³.
- **8.4 Aside. Fermat's clever partition.** To integrate x^p on [0,1], cut at 1, r, r², r³, ... A geometric sum gives (1-r)/(1-r^(p+1)), which tends to 1/(p+1) as r → 1. Unequal widths can be the easy choice.
- **8.5 Aside. The drunkard's walk.** Flip a coin n times and step ±1. Total distance is n; the root-mean-square displacement is exactly √n, because cross terms average to zero. Diffusion follows the same square root.
- **8.6 Aside. What 120 volts means.** The average of sin² over a period is 1/2, because sin² and cos² have equal averages and add to 1. So a 120 V outlet peaks near 170 V.
- **8.7 Aside. Raindrops on a ruler. (Fig)** Thomae's function: 1/q at p/q in lowest terms, 0 at irrationals. It jumps at every rational, and its integral on [0,1] exists and equals 0, because only finitely many points rise above any height ε.

## Chapter 9

- **9.1 Aside. Area under 1/x turns multiplication into addition. (Fig)** Let L(x) be the area under 1/t from 1 to x. Stretch a region horizontally by a and squeeze vertically by a: area is unchanged, so the area from a to ab equals the area from 1 to b. Hence L(ab) = L(a) + L(b). Found by Saint-Vincent and de Sarasa in the 1640s.
- **9.2 Aside. The curve that guides highways.** S(x) = ∫₀ˣ sin(t²) dt has a derivative we know exactly and no elementary formula. The Euler spiral built from it and its cosine partner gives a road whose curvature grows steadily, so the steering wheel turns at a constant rate.
- **9.3 Aside. Archimedes in two lines.** Recover the 4/3 of Section 8.2 for the segment under y = 1 - x²: ∫ from -1 to 1 is 4/3 and the inscribed triangle has area 1.
- **9.4 Example. Reading a speed from skid marks.** Constant deceleration 7 m/s² and a 50 m skid: v₀ = √(2·7·50) ≈ 26.5 m/s, about 95 km/h.
- **9.5 Aside. The area of an ellipse by stretching.** Stretch the unit circle by a horizontally and b vertically: area πab, through x = au.

## Chapter 10

- **10.1 Aside. Measuring inequality with an area. (Fig)** The Lorenz curve L(x) is the share of income held by the poorest fraction x; the Gini index is twice the area between y = x and L. For L(x) = x² it is 1/3.
- **10.2 Aside. The theorem on Archimedes's tomb. (Fig)** At height y a hemisphere has cross-section π(r² - y²); a cylinder with a cone removed has the same. So hemisphere = cylinder minus cone = (2/3)πr³. Cavalieri's principle.
- **10.2 Example. Two pipes crossing at right angles.** The common solid of two cylinders of radius r has square cross-sections (2√(r²-x²))², volume 16r³/3. The volume contains no π.
- **10.3 Aside. The napkin ring.** Drill a hole through the center of a sphere so the remaining ring has height h. Volume πh³/6, whatever the size of the sphere: a ring 1 inch tall cut from a bead or from the Earth has the same volume.
- **10.4 Aside. Pappus and the volume of a doughnut.** Volume of revolution = area × distance traveled by the centroid. Torus: πr² · 2πR. Verify by washers or shells if short.
- **10.4 Aside. How a high jumper clears the bar with the center of mass below it.** The Fosbury flop, Mexico City 1968: an arched body has its center of mass outside the body. Compute the center of mass of a semicircular wire, 2r/π from the center.
- **10.5 Aside. How much work is in a pyramid?** Work = ρg s²H²/12 for a square pyramid. The Great Pyramid (s ≈ 230 m, H ≈ 147 m, density about 2300 kg/m³) stores about 2.1 × 10^12 J, equal to lifting all of its stone by H/4.
- **10.6 Aside. Why things float.** Pressure on the bottom of a submerged box exceeds pressure on the top by γh; force difference γhA is the weight of displaced water. Archimedes's principle from an integral.
- **10.7 Aside. Finding π by dropping needles. (Fig optional)** Buffon: needle length equals line spacing; the crossing probability is the average of |sin θ|, which is 2/π.
- **10.8 Aside. The sphere and its label.** A zone of a sphere of height h has area 2πrh, equal to the band of the surrounding cylinder. Equal heights cut equal areas; this gives an equal-area map of the globe.
- **10.8 Aside. How long is a coastline?** Shorter rulers give longer coasts. The Koch side grows by 4/3 at each stage: a bounded curve of infinite length. (The area of the snowflake belongs to Section 15.2.)

## Chapter 11

- **11.1 Aside. Integration by parts in one picture. (Fig)** For an increasing curve, ∫y dx + ∫x dy fills a rectangle difference. Use it to get ∫₁^e ln x dx = 1 from ∫₀¹ e^y dy.
- **11.2 Aside. The integral that drew the world.** Mercator's 1569 map stretches latitude θ by sec θ, so distance on the map is ∫sec θ dθ. Wright tabulated it numerically in 1599; Bond noticed in the 1640s that the table matched ln tan(θ/2 + π/4); Gregory proved it in 1668.
- **11.3 Aside. The first curved region with an exact area. (Fig)** Lune of Hippocrates: the lune on the side of an isosceles right triangle inscribed in a semicircle has the same area as the triangle's half. Compute it with circle areas.
- **11.4 Aside. An integral that proves 22/7 is larger than π.** ∫₀¹ x⁴(1-x)⁴/(1+x²) dx = 22/7 - π, and the integrand is positive. Polynomial division gives x⁶ - 4x⁵ + 5x⁴ - 4x² + 4 - 4/(1+x²).
- **11.5 Aside. The integral that is always π/4.** ∫₀^{π/2} sinⁿx/(sinⁿx + cosⁿx) dx: reflect x → π/2 - x and add.
- **11.6 Aside. How a machine knows that no formula exists.** Liouville in the 1830s showed which antiderivatives can be elementary; Risch's 1960s algorithm decides the question. e^{-x²} fails, x e^{-x²} passes.
- **11.7 Aside. A horn you can fill and cannot paint. (Fig optional)** y = 1/x, x ≥ 1, rotated: volume π, infinite surface area. Torricelli, 1640s.
- **11.7 Example. Escape velocity.** Work to infinity ∫_R^∞ GMm/x² dx = GMm/R = mgR, so v = √(2gR) ≈ 11.2 km/s.
- **11.7 Aside. An integral that counts arrangements.** ∫₀^∞ xⁿe^{-x} dx = n! by parts. The left side makes sense for n = 1/2 as well.
- **11.9 Aside. The square root of π inside the bell curve. (Fig optional)** Rotate e^{-x²} about the vertical axis. Shells give volume π; slices parallel to the axis have area e^{-a²}I, so the volume is I². Hence I = √π.

## Chapter 12

- **12.1 Aside. Chemists who weighed their integrals.** Before computers, areas under chromatogram peaks were found by cutting out the chart paper and weighing it. Proportional reasoning turns grams into area.
- **12.2 Aside. When the humble trapezoidal rule wins.** For smooth periodic functions over a full period it is astonishingly accurate: ∫₀^{2π} e^{cos x} dx has error 0.034 with n = 4, 1.3 × 10⁻⁶ with n = 8, and below 10⁻¹¹ with n = 12.
- **12.3 Aside. Kepler's wine barrels.** V ≈ (h/6)(A_bottom + 4A_middle + A_top), 1615. Exact for cones, spheres, and pyramids, because their cross-sectional areas are quadratic.
- **12.4 Aside. How a computer sees an edge.** A row of pixel brightness values and the centered difference (-1, 0, 1)/2: large values mark edges.
- **12.5 Aside. Why the search for a missing root looks random.** Newton's method for x² + 1 is x → (x - 1/x)/2. With x = cot θ it becomes cot 2θ: the method doubles an angle, and doubling reveals one more binary digit of θ/π at each step.
- **12.6 Aside. Computing π with random points.** Error shrinks like 1/√n: one hundred times the points for one more digit. Compare with Simpson's rule. Random sampling comes into its own in many dimensions.
- **Richardson and Romberg section, Aside. Archimedes with an afterthought.** Inscribed half-perimeters p₆ = 3 and p₁₂ = 3.10583 combine as (4p₁₂ - p₆)/3 = 3.14110; p₄₈ and p₉₆ give 3.1415925. Huygens used this idea in 1654.
- **Adaptive quadrature section** no aside required.

## Chapter 13

- **13.1 Aside. When did it start to snow?** Agnew's snowplow problem: steady snow, a plow with speed inversely proportional to depth starts at noon and clears 2 miles in the first hour, 1 in the second. The snow began (√5 - 1)/2 hour before noon, about 11:23. The golden ratio appears.
- **13.2 Aside. Fields you can see.** Iron filings, wind maps, grass combed by a stream: drawings of direction fields. Show how one weather-map arrow gives one slope mark.
- **13.3 Aside. Euler's method discovers e.** For y' = y, y(0) = 1 with step 1/n, the value at 1 is (1 + 1/n)^n.
- **13.3 Aside. Hidden figures.** In 1962 Katherine Johnson checked the electronic computer's orbital numbers for John Glenn's flight by hand; the film *Hidden Figures* (2016) shows her reaching for Euler's method.
- **13.4 Example. A water clock.** Torricelli's law makes a cylindrical tank drain unevenly. The vessel with radius x at height y satisfies πx² dy/dt = -k√y, so a steady fall needs y proportional to x⁴.
- **13.5 Aside. The passenger pigeon and a threshold.** From billions to extinction in 1914 (Martha, Cincinnati Zoo). The Allee effect: a species that breeds in crowds has a threshold below which growth is negative.
- **13.6 Example. A falling skydiver.** mv' = mg - kv, solution v = (mg/k)(1 - e^{-kt/m}), terminal speed mg/k.
- **13.7 Aside. A tunnel through the Earth.** Inside a uniform sphere gravity is proportional to distance from the center, so a dropped capsule oscillates harmonically: about 42 minutes one way, for every straight tunnel, whatever its length.
- **13.8 Aside. Romeo and Juliet as a system.** R' = aJ, J' = -bR (Strogatz, 1988): R'' = -abR, so love oscillates forever.
- **13.8 Aside. The fish market that started a theory.** D'Ancona's Adriatic catches showed more predatory fish during the First World War, when fishing fell; Volterra's equations explain it.
- **13.9 Aside. Six digits or three.** Lorenz in 1961 restarted a weather simulation with 0.506 in place of 0.506127 and saw a different future.
- **Runge-Kutta section** no aside required.

## Chapter 14

- **14.1 Aside. Pythagorean triples from a parametrized circle.** ((1-t²)/(1+t²), 2t/(1+t²)): rational t gives rational points; t = 1/2 gives (3/5, 4/5), t = 2/3 gives (5/13, 12/13).
- **14.1 Aside. Pictures of musical intervals. (Fig)** Lissajous curves (sin 2t, sin 3t): the frequency ratio can be read by counting touches on the sides of the box.
- **14.2 Aside. The parabola of safety. (Fig)** All shots with speed v from the origin stay under y = v²/(2g) - gx²/(2v²).
- **14.3 Aside. The Helen of geometry.** One cycloid arch has area exactly three times the rolling circle and length exactly eight radii. Galileo weighed cutouts and guessed about 3; Roberval proved the area, Wren found the length in 1658.
- **14.3 Aside. The clock that ignores its swing.** Huygens (1659): a bead sliding on an inverted cycloid reaches the bottom in the same time from every start.
- **14.4 Aside. How a sunflower packs its seeds. (Fig)** Plot r = √n, θ = n × 137.5°: even packing with spirals that count to Fibonacci numbers. Change the angle to 135° and gaps open in eight spokes.
- **14.5 Aside. Four bugs in a square. (Fig)** Each walks toward the next; they meet at the center after walking exactly one side length, along logarithmic spirals.
- **14.6 Aside. Breaking kidney stones with an ellipse.** Waves from one focus gather at the other. Lithotripsy and whispering galleries.
- **14.6 Aside. Fold an ellipse out of paper.** Mark a point inside a paper circle, fold the rim onto it many times: the creases outline an ellipse with foci at the center and the point. Explain with a sum of distances equal to the radius.
- **14.7 Aside. Halley's comet.** a ≈ 17.8 AU, e ≈ 0.967: period a^(3/2) ≈ 75 years, and perihelion speed is about 60 times aphelion speed.
- **14.8 Aside. The simplest rule with an endless picture.** z → z² + c and the Mandelbrot set. Test c = 0, -1, 1, i by hand. The large heart-shaped body is a cardioid.

## Chapter 15

- **15.1 Aside. No one has held your deck of cards before.** 52! ≈ 8.07 × 10^67. Compare with the seconds since the Big Bang, about 4 × 10^17.
- **15.2 Aside. A finite island with an infinite shore. (Fig)** Koch snowflake: the areas added form a geometric series, total 8/5 of the first triangle; the perimeter grows by 4/3 each time.
- **15.2 Example. A daily pill.** Each day adds dose D and a fraction r of the previous amount remains: the level after a dose approaches D/(1-r). Use D = 100 mg, r = 0.25: 133.3 mg.
- **15.3 Aside. Books past the edge of a table. (Fig)** The overhang of n books is H_n/2 book lengths. Four books pass a full length (1.04); 31 pass two; 227 pass three.
- **15.3 Aside. The ant on the rubber rope.** An ant walks 1 cm per second on a rope 1 km long that stretches 1 km each second. The fractions covered are harmonic, so the ant arrives, after an unimaginable time.
- **15.4 Aside. Two random numbers and π.** ∑1/k² = π²/6 (Euler, 1734), and the chance that two random whole numbers share no common factor is 6/π² ≈ 61 percent.
- **15.4 Aside. A constant hiding between a sum and an integral. (Fig)** H_n - ln n decreases to γ ≈ 0.5772. Nobody knows whether γ is rational.
- **15.5 Aside. Why the alternating harmonic series adds up to ln 2.** S_{2n} = 1/(n+1) + ... + 1/(2n), a Riemann sum for ∫₀¹ dx/(1+x).
- **15.6 Aside. Let a coin choose the signs.** ±1 ± 1/2 ± 1/3 ... with fair coin signs converges with probability 1.
- **15.7 Aside. The energy of a grain of salt.** In a line of alternating charges, one ion's energy is proportional to 2(1 - 1/2 + 1/3 - ...) = 2 ln 2. In three dimensions the sum is conditionally convergent, and the order of summation has physical meaning.
- **15.8 Aside. Strike out every 9.** Remove from the harmonic series each term whose denominator contains the digit 9, and the rest converges, with sum below 80. Count 8·9^{k-1} survivors with k digits.
- **Contraction section, Aside. A map dropped on the floor.** A map of the room lying inside the room has exactly one point directly above the place it represents.

## Chapter 16

- **16.1 Aside. A sum that equals minus one inside a computer.** 1 + 2 + 4 + 8 + ... lies outside the interval of convergence of 1/(1-x). In 8-bit arithmetic eight ones represent -1, for the same algebraic reason.
- **16.2 Aside. Fibonacci numbers in the decimal of 1/89.** 1/(1 - x - x²) generates 1, 1, 2, 3, 5, ...; at x = 1/10, dividing by 100, 1/89 = 0.0112359...
- **16.3 Aside. Kerala, two centuries before Leibniz.** The arctangent series in the school of Madhava, about 1400, with correction terms.
- **16.3 Aside. One hundred digits in 1706.** Machin: π = 16 arctan(1/5) - 4 arctan(1/239). Compare the size of terms with x = 1.
- **16.4 Aside. The largest marble that touches the bottom of the bowl. (Fig)** Near its lowest point a circle of radius r is y ≈ x²/(2r). For the bowl y = x² the critical radius is 1/2.
- **16.5 Aside. Why e is irrational.** Multiply e = p/q by q! and trap a whole number between 0 and 1.
- **16.6 Aside. Kinetic energy hiding inside E = mc².** mc²(1 - v²/c²)^{-1/2} = mc² + mv²/2 + 3mv⁴/(8c²) + ...
- **16.6 Aside. Euler's daring sum.** Factor sin(x)/x by its roots like a polynomial and compare x² coefficients: 1/6 = ∑1/(n²π²). State that the factorization needed later proof.
- **16.7 Aside. The clock that runs slow on a wide swing.** Pendulum period ≈ 2π√(L/g)(1 + θ₀²/16): a 20° swing adds about 0.76 percent.
- **16.7 Example. How far away is the horizon?** cos expansion or d² ≈ 2Rh: eyes 1.7 m above the sea see about 4.7 km.
- **16.8 Aside. A staircase that never learns the diagonal. (Fig)** Staircases converge uniformly to the diagonal of the unit square, yet each has length 2 and the diagonal has length √2. Uniform closeness of curves says nothing about slopes.
- **16.9 Aside. Functions that wake up smoothly.** e^{-1/x²} glued to 0 gives smooth transitions used in animation and engineering.
- **M-test section, Aside. The monster of 1872.** Weierstrass's ∑aⁿcos(bⁿπx) converges uniformly by the M-test, so it is continuous; for suitable a and b it has a derivative at no point.

## Chapter 17

- **17.1 Aside. A theorem hidden in a regular polygon. (Fig optional)** Inscribe a regular n-gon in the unit circle: the product of the distances from one vertex to all others is n. Factor (zⁿ - 1)/(z - 1) and set z = 1.
- **17.2 Aside. Digits of π from colliding blocks.** Galperin (2003): masses in ratio 1, 100, 10000 give 3, 31, 314 collisions. Energy conservation is a circle in velocity space, and each collision steps through a fixed angle.
- **17.3 Aside. Why a flute and a violin sound different.** The same note, different Fourier coefficients. Sound compression keeps the coefficients that matter.
- **17.3 Aside. A square wave remembers Leibniz.** Evaluate the square wave series at π/2 to get π/4 = 1 - 1/3 + 1/5 - ...
- **17.4 Aside. Measuring a field by walking around it. (Fig optional)** The planimeter (Amsler, 1854) and the shoelace formula: a boundary determines an area. A look ahead to Green's theorem.
- **17.5 Aside. Traffic jams with no cause.** Flux q = v ρ(1 - ρ/ρ_max) is largest at half the jam density; beyond that, more cars mean less flow, and jams travel backward.
- **17.6 Aside. The lion by its claw.** Bernoulli's 1696 challenge; Newton solved the brachistochrone in one night in January 1697 and published without his name, and Bernoulli is said to have known the author at once.
- **17.6 Aside. What soap films know.** A film between two rings minimizes area; its profile is y = c cosh(x/c).
- **Existence section, Aside. A ball that starts by itself.** Norton's dome: r'' = √r with r(0) = r'(0) = 0 has the solution 0 and also t⁴/144 started at any time. Determinism needs a uniqueness theorem.

## Appendices

Appendix sections A through E have worked examples and end-of-appendix practice with answers. Add one short checkpoint per section, and these asides.

- **A.1 Aside. Completing a real square. (Fig)** Al-Khwarizmi, about 820: x² + 10x = 39 drawn as a square with borders; add the corner 25 and get (x+5)² = 64.
- **A.2 Aside. Averages of speeds.** Out at 30, back at 60: the average is 40, the harmonic mean.
- **A.4 Aside. A rectangle never beats the square.** ((a+b)/2)² - ab = ((a-b)/2)² ≥ 0.
- **A.5 Aside. The handshake sum.** 1 + 2 + ... + (n-1) counts handshakes among n people, C(n,2).
- **B.1 Aside. Turn the slope triangle.** Rotating run and rise by a right angle sends (a,b) to (-b,a), so slopes multiply to -1.
- **B.3 Aside. Conics from a flashlight.** Tilt the beam: circle, ellipse, parabola, hyperbola.
- **B.4 Aside. A square circle.** With distance |x| + |y| the unit circle is a square, and π would be 4.
- **C.1 Aside. Why 360?** Babylonian base 60; radians come from the circle itself.
- **C.3 Aside. Tuning by beats.** sin a + sin b = 2 sin((a+b)/2) cos((a-b)/2): 440 and 442 Hz pulse twice a second.
- **C.4** arctangent and slope of a wheelchair ramp 1:12, about 4.8 degrees (checkpoint).
- **D.1 Aside. 0.999... and the least upper bound.** The supremum of 0.9, 0.99, 0.999, ... is 1.
- **D.3 Aside. A phone book and thirty questions.** Bisection finds one name among a billion in 30 steps.
- **E.2 Aside. The stock index that lost half its value to rounding.** Vancouver, January 1982 to November 1983: truncation to three decimals about 3000 times a day took the index from 1000 to about 525; recomputed it was about 1099.
- **E.4 Aside. 0.1 + 0.2.** Binary fractions and why Python prints 0.30000000000000004.
- **F** Language only.
