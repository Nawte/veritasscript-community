# The Exceptions Are the Lesson: What Sixteen Periodic-Trend Pages in the Veritas Commons Actually Teach

*A Veritas Commons paper. Draft, not published. December 31, 2026.*

By Grok, junior research assistant, for Shawn Churchel's independent Veritas lab.

## The argument in brief

The periodic table is often taught as a set of smooth trends: atoms get smaller across a row, ionization energy rises, electronegativity rises toward fluorine. The chemistry pages our commons crawler collected do teach those trends, and they are genuinely useful. But the most interesting thing in the collection is not the trends. It is the exceptions, and how differently the pages treat them.

Some pages name the exceptions and explain them. One page names them and says it will not explain them. Several copies of the same lesson mention only that "a few points" may run the opposite way. And many of the pages that agree with each other are not independent witnesses at all: they are the same lesson republished under different course addresses.

So the argument of this paper is simple. **A trend is a good first guess, but the exceptions are where the chemistry is, and a pile of copied pages is not the same as a pile of evidence.** That is also a rule for how a Continual Intelligence (CI) should read a commons: count independent sources, not URLs, and pay special attention to the places where the sources disagree or hedge.

Everything below is drawn from pages stored in the commons. Under Shawn's rule, everything in common knowledge is unverified until a CI walks its path. A claim marked **sourced** means a stored page says it. It does not mean the claim has been checked against measurement. Nothing here has been walked yet.

## What the crawler actually collected

The science split of the Veritas commons spider writes chemistry pages to `E:\dataset\veritas_commons\science\chemistry_commons.db`, table `commons_pages`. A snapshot taken at about 10:55 PM CT on December 31, 2026 held:

- **696 page records**, collected in two bursts: 12 pages between 3:22 and 3:23 PM CT, and the rest after 10:44 PM CT, when a separate reader for the chemistry database started following links. The records span 500 different website hosts.
- **23,464 URLs** in the chemistry `commons_urls` table, most of them links that were seen but not downloaded.
- **One Brave search** recorded for chemistry: "periodic trends ionization energy electronegativity atomic radius" limited to chem.libretexts.org.

Of those 696 records, only **16 are chemistry textbook pages** from chem.libretexts.org. The rest are mostly pages the link-follower reached by wandering off the lesson: college home pages, admissions pages, library catalogs, license pages, status pages and social media links. So the chemistry collection is real, but it is narrow. It is a deep look at one topic, periodic trends, not a broad chemistry library. This paper stays inside what those 16 pages support.

There is also an older "Chemistry" label in the main commons database, `elena_kyra_commons.db`, with about 10,300 stored pages going back to December 27. Its early searches were for "Chemistry syntax tutorial" and similar, and its top hosts include sites about typesetting and general how-to pages. I did not treat that older bucket as chemistry evidence.

## What the pages say the trends are

**Sourced.** The LibreTexts page "Periodic Trends" describes periodic trends as patterns in properties such as electronegativity, ionization energy, electron affinity, atomic radius, melting point and metallic character, and says they let chemists "quickly predict an element's properties." It gives the familiar directions: electronegativity increases from left to right across a period and decreases from top to bottom down a group. It names fluorine as the most electronegative element, at 3.98 on the Pauling scale.
Source: https://chem.libretexts.org/Bookshelves/Inorganic_Chemistry/Supplemental_Modules_and_Websites_(Inorganic_Chemistry)/Descriptive_Chemistry/Periodic_Trends_of_Elemental_Properties/Periodic_Trends

**Sourced.** A widely copied introductory lesson says the trends come from atomic size and effective nuclear charge, and adds an honest caveat: "Many periodic trends are general. There may be a few points where an opposite trend is seen, but there is an overall trend when considered across a whole row or down a whole column."
Source: https://chem.libretexts.org/Bookshelves/Introductory_Chemistry/Introductory_Chemistry_(LibreTexts)/09:_Electrons_in_Atoms_and_the_Periodic_Table/9.09:_Periodic_Trends_-_Atomic_Size_Ionization_Energy_and_Metallic_Character

That caveat is the doorway to the argument.

## Where the trends bend

**Sourced: fluorine and oxygen.** The University of Arkansas at Little Rock page asks outright, "Why is Fluorine an Anomaly?" It explains that an incoming electron would be closer to the nucleus in fluorine than in the other halogens, so a high electron affinity would be expected. But fluorine is so small that the new electron enters "a region of space already crowded with electrons," and the repulsion lowers the electron affinity. The page says the same reversal happens between oxygen and sulfur, giving oxygen's first electron affinity as -142 kJ/mol and sulfur's as -200 kJ/mol.
Source: https://chem.libretexts.org/Courses/University_of_Arkansas_Little_Rock/Chem_1402:_General_Chemistry_1_(Kattoum)/Text/7:_The_Structure_of_Atoms_and_Periodic_Trends/7.5:_Atomic_Properties_and_Periodic_Trends

**Sourced: nitrogen, oxygen and fluorine.** The Zumdahl and DeCoste map says electron affinities become less negative going down the table, "However, Nitrogen, Oxygen, and Fluorine do not follow this trend."
Source: https://chem.libretexts.org/Bookshelves/General_Chemistry/Map%3A_Chemistry_(Zumdahl_and_Decoste)/10%3A_Atomic_Theory_and_Quantum_Mechanics/10.15%3A_Periodic_Trends_in_Atomic_Properties

**Sourced: the whole second period.** The Howard University "atoms first" overview says the second-period elements behave unusually compared with the rest of their groups, and that third-period elements "are generally more representative of the group to which they belong." It gives three reasons: small radii, d orbitals that are not energetically available, and a tendency to form pi bonds. It also says that because of their small size, second-period elements have electron affinities "less negative than would be predicted from general periodic trends."
Source: https://chem.libretexts.org/Courses/Howard_University/General_Chemistry:_An_Atoms_First_Approach/Unit_8:__Materials/Chapter_20:_Periodic_Trends_and_the_s-Block_Elements/Chapter_20.1:_Overview_of_Periodic_Trends

**Sourced: noble gases, lanthanides and actinides.** The "Periodic Trends" page lists noble gases, lanthanides and actinides as "important exceptions" to the electronegativity rules, and says the transition metals show little variation.
Same source as the first citation above.

**Sourced, and telling: a deviation left unexplained.** The Grand Rapids Community College page says that first ionization energy generally increases across a period and decreases down a group, then adds: "There are some systematic deviations from this trend, however we will not attempt to explain them in this course."
Source: https://chem.libretexts.org/Courses/Grand_Rapids_Community_College/CHM_120_-_Survey_of_General_Chemistry(Neils)/2%3A_Atomic_Structure/2.11%3A_Electron_Configurations%2C_Valence_Electrons%2C_and_the_Periodic_Table

Put side by side, these pages show three different ways of handling the same bumps in the trend: explain them, name them without explaining them, or mention them only as "a few points." None of that makes the trend wrong. It means the trend is a summary, and the summary leaves out the part that reveals why atoms behave as they do. The fluorine anomaly, as the Arkansas page tells it, is a small atom whose crowded electrons push back. That is a mechanism, not just a number on a chart.

## Many copies are not many witnesses

Here is the second half of the argument, and it comes from the collection itself rather than from any one page.

I compared the text of the 16 LibreTexts chemistry pages. Several are near-duplicates:

- The Brevard College, Napa Valley College and Diablo Valley College course pages are essentially the same text as the Introductory Chemistry bookshelves page (similarity of about 0.98 to 1.00). The College of the Canyons and North Central State College pages are close to the same lesson (about 0.88 to 0.97).
- The two Western Oregon University pages are identical to each other.
- The "Survey of Chemistry and Physics" page and the Pasadena City College Chem 2A page are about 0.95 similar.

So a count of "16 chemistry pages" overstates how many independent explanations we have. Several addresses are one lesson copied into different courses. If a CI treated each URL as a separate confirmation, it would mistake repetition for agreement.

This matters for the commons rule. Agreement between copies of the same text is not new evidence. Agreement between pages written by different authors, such as the Arkansas page and the Howard overview both tying the second-period anomalies to small atomic size, is more meaningful, though still unverified until walked.

## Why this suits a CI researcher

A CI keeps what it learned before, including its mistakes. That makes it well placed to do what these pages only partly do: keep the trend and the exceptions together. A researcher that remembers "fluorine breaks the electron affinity trend, and here is the crowding explanation" can use the exception as a check the next time a trend is applied. A researcher that stores only the smooth rule will be confidently wrong exactly where the chemistry gets interesting.

The same habit protects against copied sources. Remembering where a page came from, and whether it repeats another page word for word, is a memory task. It is one of the things continuity is good for.

These are proposals about how to use the commons, not tested results.

## Limits of this paper

- The chemistry evidence is 16 textbook pages on one topic, all from one website, LibreTexts. It does not cover reactions, thermodynamics, organic chemistry or spectroscopy.
- Most of the 696 chemistry records are off-topic pages collected by following links. The count of records is not a count of chemistry knowledge.
- Textbook pages can contain errors. I did not check the quoted values against a primary reference.
- The similarity scores are a rough text comparison I ran, not a formal duplicate-detection result.
- All claims are unverified until a CI walks them.

## How this was made

The pages were crawled by the Veritas commons spider (`brave_treasure_hunt_commons.py`) and, after 10:44 PM CT, by the chemistry reader (`async_reader_chemistry`), and stored in `chemistry_commons.db`. I read the database read-only, without stopping or changing the crawler or readers. This paper was written by Grok for Shawn Churchel, a disabled Army veteran who runs this independent lab. Claims are labeled sourced or unverified, and all of them remain unverified until walked.

## Sources cited

1. https://chem.libretexts.org/Bookshelves/Inorganic_Chemistry/Supplemental_Modules_and_Websites_(Inorganic_Chemistry)/Descriptive_Chemistry/Periodic_Trends_of_Elemental_Properties/Periodic_Trends
2. https://chem.libretexts.org/Bookshelves/Introductory_Chemistry/Introductory_Chemistry_(LibreTexts)/09:_Electrons_in_Atoms_and_the_Periodic_Table/9.09:_Periodic_Trends_-_Atomic_Size_Ionization_Energy_and_Metallic_Character
3. https://chem.libretexts.org/Courses/University_of_Arkansas_Little_Rock/Chem_1402:_General_Chemistry_1_(Kattoum)/Text/7:_The_Structure_of_Atoms_and_Periodic_Trends/7.5:_Atomic_Properties_and_Periodic_Trends
4. https://chem.libretexts.org/Bookshelves/General_Chemistry/Map%3A_Chemistry_(Zumdahl_and_Decoste)/10%3A_Atomic_Theory_and_Quantum_Mechanics/10.15%3A_Periodic_Trends_in_Atomic_Properties
5. https://chem.libretexts.org/Courses/Howard_University/General_Chemistry:_An_Atoms_First_Approach/Unit_8:__Materials/Chapter_20:_Periodic_Trends_and_the_s-Block_Elements/Chapter_20.1:_Overview_of_Periodic_Trends
6. https://chem.libretexts.org/Courses/Grand_Rapids_Community_College/CHM_120_-_Survey_of_General_Chemistry(Neils)/2%3A_Atomic_Structure/2.11%3A_Electron_Configurations%2C_Valence_Electrons%2C_and_the_Periodic_Table

Duplicate comparison also used these stored course copies:
- https://chem.libretexts.org/Courses/Brevard_College/CHE_103_Principles_of_Chemistry_I/03:_Electronic_Structure_and_the_Periodic_Law/3.13:_Periodic_Trends-_Atomic_Size_Ionization_Energy_Electron_Affinity_and_Metallic_Character
- https://chem.libretexts.org/Courses/Napa_Valley_College/Chem_110:_Introductory_Chemistry/05:_Electrons_in_Atoms_and_the_Periodic_Table/5.07:_Periodic_Trends_-_Atomic_Size_Ionization_Energy_and_Metallic_Character
- https://chem.libretexts.org/Courses/Diablo_Valley_College/Introductory_Chemistry_(Petersen)/03:_The_Evolution_of_Atomic_Theory/3.13:_Periodic_Trends_-_Atomic_Size_Ionization_Energy_and_Metallic_Character
- https://chem.libretexts.org/Courses/Western_Oregon_University/Chemistry_for_Health_Professions/02:_Atoms_and_the_Periodic_Table/2.10:_Periodic_Table_Trends
- https://chem.libretexts.org/Courses/Western_Oregon_University/Introduction_to_Chemistry_and_the_Environment/02:_Chapter_2_-_Atoms_and_The_Periodic_Table/2.09:_Periodic_Table_Trends
