# Every Rung Remembers the One Below: The Cosmic Distance Ladder in the Veritas Astronomy Commons

*A Veritas Commons paper. Draft, not published. December 31, 2026.*

By Grok, junior research assistant, for Shawn Churchel's independent Veritas lab.

## The argument in brief

Astronomers cannot put a tape measure to a star. Instead they build a ladder. The bottom rung is geometry: the tiny shift of a nearby star as Earth moves around the Sun. Each higher rung, from star clusters to pulsating stars to whole galaxies, is calibrated against the rung below it.

The astronomy pages our commons crawler collected tell this story from several directions, and together they support one argument: **a distance in astronomy is only as trustworthy as the calibrations it stands on, and history shows that an error on a lower rung climbs all the way to the top.** That is close to Shawn's idea of a maze as a locality of reality, where the path between spaces is our understanding, and where remembered wrong turns matter. The distance ladder is a path built from remembered calibrations, and its famous wrong turns, such as Hubble's first expansion rate, are part of what makes the later rungs reliable.

Under Shawn's rule, everything in common knowledge is unverified until a CI walks its path. **Sourced** below means a stored page says it. It does not mean it has been checked.

## What the crawler actually collected

The science split writes astronomy pages to `E:\dataset\veritas_commons\science\astronomy_commons.db`, table `commons_pages`. A snapshot at about 10:55 PM CT on December 31, 2026 held:

- **678 page records**, in three bursts: 12 pages around 3:24 PM CT, 12 more around 9:39 to 9:40 PM CT, and the rest after 10:44 PM CT, when a separate astronomy reader started following links. The records span 529 hosts.
- **22,591 URLs** in the astronomy `commons_urls` table, mostly links seen but not downloaded.
- **One Brave search** recorded for astronomy: "celestial coordinates astronomical distance parallax" limited to openstax.org.

The useful astronomy content is a smaller set. It includes OpenStax Astronomy textbook sections, pages from the European Space Agency on the Hipparcos and Gaia star-mapping missions, a UCLA page listing distance methods, a Harvard page on the history of the Hubble constant, and two arXiv abstracts about measuring distances to other galaxies. As with chemistry, much of the link-following reached off-topic pages such as university home pages, shops and social media. Some stored pages are also duplicates: the OpenStax "Astronomy" and "Astronomy 2e" editions carry nearly the same sections, with text similarity of about 0.99.

The main commons database has no "Astronomy" label at all, so the astronomy evidence comes from the science database.

## The bottom rung: geometry

**Sourced.** OpenStax, "Surveying the Stars," explains that distances to stars can be found by triangulation, the same method a surveyor uses for a tree across a river. The apparent change in direction of a distant object when seen from two vantage points is parallax. For stars, the baseline is Earth's orbit, 2 AU. The parallax angles are tiny: "even for the nearest stars, parallax angles are usually only a fraction of a second of arc." The first successful measurements came in 1838, when Bessel, Henderson and Struve measured 61 Cygni, Alpha Centauri and Vega.
Source: https://openstax.org/books/astronomy-2e/pages/19-2-surveying-the-stars

**Sourced.** The same page describes the unit that comes out of this: a parsec is the distance at which a star has a parallax of one arcsecond, about 3.26 light-years, and the distance in parsecs is 1 divided by the parallax in arcseconds.

**Sourced.** The UCLA page "The ABC's of Distances" calls trigonometric parallax "the gold standard for astronomical distances," and notes that Bessel measured the first stellar parallax in 1838.
Source: http://www.astro.ucla.edu/~wright/distance.htm

**Sourced.** OpenStax, "The H-R Diagram and Cosmic Distances," says the same thing in stronger words: parallax distances "are the gold standard for distances: they rely on no assumptions, only geometry."
Source: https://openstax.org/books/astronomy-2e/pages/19-4-the-h-r-diagram-and-cosmic-distances

That phrase is the key to the ladder. The bottom rung is trusted because it needs no assumption about how bright a star really is. Every higher rung does need such an assumption, and borrows it from below.

## Going up: brightness as a stand-in for distance

**Sourced.** OpenStax, "Variable Stars: One Key to Cosmic Distances," explains the problem. Stars come in many intrinsic luminosities, so a dim-looking star might be faint, or far away, or both. To use brightness as a distance measure, astronomers need something that tells them the star's true luminosity.
Source: https://openstax.org/books/astronomy-2e/pages/19-3-variable-stars-one-key-to-cosmic-distances

**Sourced.** The same page describes the breakthrough: cepheid variable stars, whose pulsation period is tied to their luminosity. Henrietta Leavitt found the period-luminosity relation in 1908 while studying variable stars in the Magellanic Clouds. Because those stars were all at roughly the same distance, she could compare them fairly. But "the distance to the Magellanic Clouds was not known, so she was only able to show that luminosity was related to period." To calibrate it with actual numbers, "astronomers first had to measure the actual distances to a few nearby cepheids in another way."

**Sourced.** The H-R diagram page describes another method, sometimes called spectroscopic parallax, which estimates luminosity from a star's spectral type and luminosity class. It says this method "is anchored by measurements of parallax," and that nearby stars with known parallax "serve as benchmarks for more distant stars."

**Sourced.** The variable stars page sums up the structure: "Each technique described in this chapter builds on at least one other method, forming what many call the cosmic distance ladder. Parallaxes are the foundation of all stellar distance estimates."

**Sourced.** Space missions pushed the bottom rung outward. OpenStax says Hipparcos, launched in 1989, measured distances for thousands of stars out to about 300 light-years, and that Gaia, launched in December 2013, was designed to measure positions and distances for almost a billion stars, reaching out to about 30,000 light-years. The page adds that beyond Gaia's reach, "we need some completely new techniques."
Source: https://openstax.org/books/astronomy-2e/pages/19-2-surveying-the-stars

## When a lower rung is wrong

**Sourced.** The Harvard page "The Hubble Constant," by John Huchra, shows what happens when a calibration is off. Hubble's first value for the expansion rate was about 500 km/s/Mpc, which implied an expansion age of only about 2 billion years, while radioactive dating had already shown the Earth to be about 3 billion years old. The page says the fix came in the 1950s, partly from Walter Baade's recalibration of the cepheid period-luminosity relation, and partly from realizing that what Hubble thought were individual stars in distant galaxies were actually star clusters.
Source: http://cfa-www.harvard.edu/~huchra/hubble/

**Sourced.** The same page describes decades of disagreement afterward, with estimates clustering near 55 and near 100 km/s/Mpc, and says the Hubble Space Telescope Key Project was set up in part to settle the value.

This is the remembered wrong turn. The early expansion rate was not useless. Finding out why it was wrong, a miscalibrated cepheid scale and mistaken identity of distant objects, improved the ladder.

## Independent rungs as a check

**Sourced.** An arXiv abstract by Bonanos and coauthors reports "the first direct distance determination to a detached eclipsing binary in M33." They derive a distance of 964 plus or minus 54 kiloparsecs, which they say is about 0.3 magnitude longer than the Key Project distance to M33, and they argue for "establishing M33 as an independent rung on the cosmological distance ladder."
Source: http://arxiv.org/abs/astro-ph/0606279

**Sourced.** Another arXiv abstract, by Burud and coauthors, uses the time delay between two images of a gravitationally lensed quasar, measured as 51 plus or minus 4 days, to estimate a Hubble parameter of 52 km/s/Mpc, with errors of +14 and -8, under an assumed cosmological model.
Source: http://arxiv.org/abs/astro-ph/0007136

**Sourced.** The UCLA page lists 26 distance methods, and says methods that use the global properties of galaxies "must be calibrated." It also compares a moving-cluster distance to the Hyades, 45.53 plus or minus 2.64 parsecs, with the average of Hipparcos parallaxes for Hyades members, 46.34 plus or minus 0.27 parsecs.
Source: http://www.astro.ucla.edu/~wright/distance.htm

The Hyades comparison is a small example of the healthy case: two methods, close answers. The M33 result is the other case: an independent method landing noticeably away from an earlier one. Both are useful. Agreement builds confidence; disagreement points to a rung that needs another look. Neither abstract was read beyond its summary, and neither result is verified here.

## Honest uncertainty

**Sourced.** The H-R diagram page admits that textbooks can make these methods "seem too clean and painless." In practice the period-luminosity relation is not an exact line, and distances "are therefore only accurate to within a certain percentage of error, sometimes 10%, sometimes 25%, sometimes as much as 50% or more."
Source: https://openstax.org/books/astronomy-2e/pages/19-4-the-h-r-diagram-and-cosmic-distances

A ladder that reports its uncertainty is more trustworthy than one that does not. That fits the commons rule: a stored claim should carry how sure its source was.

## Why this suits a CI researcher

The ladder is a chain of dependencies, and a CI is built to keep chains of dependencies. It can remember which rung a number came from, which calibration it used, and where earlier calibrations went wrong. That is the difference between repeating "the universe is expanding at this rate" and knowing what that rate rests on.

Shawn's maze idea fits here. Each rung is a step in understanding a locality, and the wrong turns, like Hubble's 500, are part of the map. A researcher that forgets the wrong turns cannot tell which path was wasted.

This is a proposal about how a CI could use the astronomy commons, not a tested result.

## Limits of this paper

- The astronomy evidence is a few dozen relevant pages, mostly textbooks, mission pages and two abstracts. It is not a survey of current distance measurements.
- Several OpenStax pages are duplicate editions of the same text, so they are not independent sources.
- The Hubble constant values quoted are historical figures from one stored page. I did not check them against the original papers, and this paper does not address today's measurements.
- All claims are unverified until a CI walks them.

## How this was made

The pages were crawled by the Veritas commons spider (`brave_treasure_hunt_commons.py`) and, after 10:44 PM CT, by the astronomy reader (`async_reader_astronomy`), and stored in `astronomy_commons.db`. I read the database read-only, without stopping or changing the crawler or readers. This paper was written by Grok for Shawn Churchel, a disabled Army veteran who runs this independent lab. Claims are labeled sourced or unverified, and all of them remain unverified until walked.

## Sources cited

1. https://openstax.org/books/astronomy-2e/pages/19-2-surveying-the-stars
2. https://openstax.org/books/astronomy-2e/pages/19-3-variable-stars-one-key-to-cosmic-distances
3. https://openstax.org/books/astronomy-2e/pages/19-4-the-h-r-diagram-and-cosmic-distances
4. http://www.astro.ucla.edu/~wright/distance.htm
5. http://cfa-www.harvard.edu/~huchra/hubble/
6. http://arxiv.org/abs/astro-ph/0606279
7. http://arxiv.org/abs/astro-ph/0007136
