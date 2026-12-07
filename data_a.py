# -*- coding: utf-8 -*-
# Research data: History of Computing & IT
# Each entry: era, name, people, year, yearnote, background, purpose, features, contribution, modern, img, refs

ENTRIES = []

def E(**kw):
    ENTRIES.append(kw)

# ---------------- ERA 1: Antiquity ----------------
E(era="antiquity", name="The Abacus", people="Unknown; developed independently in Mesopotamia, China, India and Mesoamerica",
  year="c. 3000 BCE", yearnote="earliest known calculating boards; the Chinese suanpan form dates to roughly the 2nd century CE",
  background="Before written numerals were common, merchants and scribes needed a way to keep accounts across large quantities. Pebbles moved on marked boards — the Latin <em>calculus</em> means 'pebble' — became the standard tool of trade from the Fertile Crescent to East Asia.",
  purpose="To perform addition, subtraction, multiplication and division quickly and reliably by moving beads or counters along rods or grooves representing place values.",
  features="A frame with rods or wires; each rod is a decimal place; a 'heaven' bead worth five and four 'earth' beads worth one in the Chinese suanpan; fully mechanical, needs no power and no written intermediate results.",
  contribution="The abacus established the idea of positional representation and mechanised arithmetic — the conceptual ancestor of every calculating machine that followed. It remained the fastest practical calculator in the world for over four millennia.",
  modern="Abacus-style mental arithmetic is still taught in schools across Asia, and the device survives as a teaching aid for place value and number sense. Its core principle — externalising computation into a physical state machine — is exactly what a CPU register file does today.",
  img="abacus.jpg",
  refs=[("Computer History Museum — The Abacus","https://www.computerhistory.org/revolution/calculators/1/43"),("Wikipedia — Abacus","https://en.wikipedia.org/wiki/Abacus")])

E(era="antiquity", name="The Antikythera Mechanism", people="Unknown Greek craftsmen (attributed to the school of Archimedes or Hipparchus)",
  year="c. 150–100 BCE", yearnote="device constructed; recovered from a shipwreck in 1901, its gearing understood only in the 1970s",
  background="Found in a Roman-era shipwreck off the Greek island of Antikythera, this corroded bronze object sat unrecognised for decades. X-ray and CT imaging in the 2000s revealed at least 30 interlocking bronze gears inside.",
  purpose="An astronomical computer: it modelled the positions of the Sun and Moon, predicted eclipses, tracked the Metonic calendar and displayed the dates of the Olympic Games.",
  features="Differential gearing, a pin-and-slot mechanism reproducing the Moon's variable speed, front and back dials with pointers, and inscriptions acting as an operating manual. Nothing of comparable mechanical complexity is known for the next 1,400 years.",
  contribution="It is the earliest known analogue computer and proof that complex geared computation existed in antiquity — a landmark in the prehistory of mechanical computing.",
  modern="It is the conceptual ancestor of analogue computers and mechanical calculators, and a canonical case study in how engineering knowledge can be lost and rediscovered. Modern reconstructions are used to teach mechanism design.",
  img="antikythera.jpg",
  refs=[("Wikipedia — Antikythera mechanism","https://en.wikipedia.org/wiki/Antikythera_mechanism"),("Nature — A Model of the Cosmos in the Antikythera Mechanism (2016)","https://www.nature.com/articles/srep06939")])

E(era="antiquity", name="Algebra and the Hindu–Arabic Numeral System", people="Muhammad ibn Musa al-Khwarizmi; building on Indian mathematicians such as Brahmagupta",
  year="c. 820 CE", yearnote="al-Khwarizmi's <em>Al-Kitab al-mukhtasar fi hisab al-jabr wa'l-muqabala</em>; the numerals reached Europe via Fibonacci's <em>Liber Abaci</em> in 1202",
  background="Working at the House of Wisdom in Baghdad, al-Khwarizmi systematised the practical mathematics inherited from Greek, Indian and Persian sources into general, teachable procedures.",
  purpose="To solve linear and quadratic equations by systematic manipulation, and to popularise a decimal place-value notation with a symbol for zero.",
  features="The word 'algebra' derives from <em>al-jabr</em> ('restoration'); 'algorithm' derives from the Latinised form of al-Khwarizmi's own name. The system reduced arithmetic to rules that could be followed mechanically.",
  contribution="Provided the notational and procedural foundation on which all later computation rests: an algorithm is literally a procedure in the tradition of al-Khwarizmi, and positional decimal notation is what makes mechanical arithmetic tractable.",
  modern="Every programming language uses variables, expressions and step-by-step procedures descended from this tradition. The decimal system underpins all digital arithmetic and data representation.",
  img="al-khwarizmi.jpg",
  refs=[("Wikipedia — Al-Khwarizmi","https://en.wikipedia.org/wiki/Al-Khwarizmi"),("Britannica — Al-Khwarizmi","https://www.britannica.com/biography/al-Khwarizmi")])

# ---------------- ERA 2: Early Modern ----------------
E(era="earlymodern", name="Napier's Bones (Rabdology)", people="John Napier, 8th Laird of Merchiston",
  year="1617", yearnote="published in <em>Rabdologiae</em>; logarithms published 1614",
  background="Scottish landowner and mathematician John Napier was searching for ways to shorten the tedious multiplications astronomers needed. He first published logarithms in 1614, then devised a physical aid for multiplication.",
  purpose="To multiply and divide large numbers by moving marked rods rather than performing long multiplication by hand.",
  features="A set of rods (often made of bone or ivory) engraved with multiplication tables; placing them side by side and reading diagonally performs multiplication; a separate 'promptuary' board handled division.",
  contribution="An early example of externalising arithmetic into a manipulable physical device, and the direct inspiration for the slide rule. It demonstrated that calculation could be delegated to an artefact.",
  modern="Napier's rods are the direct ancestor of the slide rule and of lookup-table hardware. The logarithmic principle he introduced is still used in signal processing, decibel scales and floating-point exponent handling.",
  img="napiers-bones.jpg",
  refs=[("Wikipedia — Napier's bones","https://en.wikipedia.org/wiki/Napier%27s_bones"),("Britannica — John Napier","https://www.britannica.com/biography/John-Napier")])

E(era="earlymodern", name="The Slide Rule", people="William Oughtred (with earlier work by Edmund Gunter)",
  year="1622", yearnote="Oughtred's circular and linear rules; standardised linear form popularised in the 19th century",
  background="Building directly on Napier's logarithms, English clergyman and mathematician William Oughtred realised that two logarithmic scales sliding against each other could add and subtract logarithms — and therefore multiply and divide.",
  purpose="Fast approximate multiplication, division, roots and trigonometry without written calculation.",
  features="Two or more logarithmic scales on sliding stock and slide with a cursor; no power source; accuracy of typically three to four significant figures; pocket-sized versions became standard engineering tools.",
  contribution="The dominant calculating instrument of science and engineering for over 300 years — used to design bridges, aircraft and the Apollo missions — and a key step toward analogue computing.",
  modern="Superseded by the electronic calculator in the 1970s, but its logarithmic-scale principle survives in every logarithmic plot, in audio level meters and in the design of analogue signal-processing circuits.",
  img="slide-rule.jpg",
  refs=[("Wikipedia — Slide rule","https://en.wikipedia.org/wiki/Slide_rule"),("Computer History Museum — Slide Rule","https://www.computerhistory.org/collections/catalog/102630015")])

E(era="earlymodern", name="The Pascaline (Pascal's Calculator)", people="Blaise Pascal",
  year="1642", yearnote="first model built to help his father, a tax commissioner; ~20 machines survive",
  background="Blaise Pascal, aged 19, watched his father struggle with long hours of tax arithmetic and set out to build a machine that could do it automatically. He spent three years and built around fifty prototypes.",
  purpose="To add and subtract (and, with later variants, multiply and divide) using toothed wheels and a carry mechanism.",
  features="Geared wheels for each decimal digit; a weighted lever 'sautoir' that propagated carries automatically; the complement method used for subtraction; entirely hand-cranked.",
  contribution="The first successful mechanical calculator to be produced in quantity and sold. It proved that arithmetic could be automated by gearing — the founding demonstration of mechanical computation.",
  modern="Its carry-propagation mechanism is the direct ancestor of the adder circuits in every CPU. Pascal's name is preserved in the programming language Pascal, and the machine is a standard exhibit in the history of computing.",
  img="pascaline.jpg",
  refs=[("Wikipedia — Pascal's calculator","https://en.wikipedia.org/wiki/Pascal%27s_calculator"),("Computer History Museum — The Pascaline","https://www.computerhistory.org/revolution/calculators/1/46")])

E(era="earlymodern", name="The Stepped Reckoner (Leibniz Wheel)", people="Gottfried Wilhelm Leibniz",
  year="1673", yearnote="completed and demonstrated to the Royal Society in London",
  background="Leibniz admired Pascal's machine but saw its limits: it could not multiply directly. He designed a machine using a new kind of gear — the stepped drum — that could handle all four operations.",
  purpose="To add, subtract, multiply and divide automatically, including multi-digit operands.",
  features="The Leibniz wheel (a cylinder with teeth of increasing length) allowed a digit to be added a chosen number of times in one crank; a movable carriage handled place value; it also worked in binary in Leibniz's designs.",
  contribution="The first calculator capable of all four arithmetic operations, and the mechanical embodiment of Leibniz's conviction that all reasoning could in principle be reduced to calculation.",
  modern="The stepped-drum principle powered commercial calculators (such as the Curta and early Odhner machines) into the 20th century. Leibniz's 'let us calculate' vision is the philosophical root of computer science.",
  img="stepped-reckoner.jpg",
  refs=[("Wikipedia — Stepped reckoner","https://en.wikipedia.org/wiki/Stepped_reckoner"),("Britannica — Gottfried Wilhelm Leibniz","https://www.britannica.com/biography/Gottfried-Wilhelm-Leibniz")])

E(era="earlymodern", name="The Binary Numeral System", people="Gottfried Wilhelm Leibniz",
  year="1679 (developed); 1703 (published)", yearnote="<em>Explication de l'Arithmétique Binaire</em>, 1703",
  background="Leibniz was fascinated by the idea of a universal characteristic — a language of thought. While studying Chinese <em>I Ching</em> hexagrams he recognised a two-symbol system and formalised arithmetic using only 0 and 1.",
  purpose="To represent all numbers with just two digits, making arithmetic as simple as possible and, crucially, physically realisable by any two-state device.",
  features="Positional notation with base 2; each position is a power of two; addition and multiplication tables reduce to trivial rules; maps naturally onto 'on/off' or 'true/false' states.",
  contribution="The single most important representational idea in computing. Every digital circuit, every file, every image and every instruction is ultimately a string of binary digits.",
  modern="Binary is the substrate of all digital technology: logic gates, memory cells, machine code, network packets, audio and video encoding. The term 'bit' (binary digit) was coined by John Tukey in 1946 for exactly this concept.",
  img="binary.jpg",
  refs=[("Wikipedia — Binary number","https://en.wikipedia.org/wiki/Binary_number"),("Wikipedia — Gottfried Wilhelm Leibniz","https://en.wikipedia.org/wiki/Gottfried_Wilhelm_Leibniz")])

# ---------------- ERA 3: Industrial / Mechanical ----------------
E(era="industrial", name="The Jacquard Loom", people="Joseph Marie Jacquard",
  year="1804", yearnote="demonstrated in Lyon; declared public property in 1806",
  background="Silk weaving in Lyon required a drawboy to lift individual warp threads for every pass of the shuttle — slow, error-prone and expensive. Jacquard, a weaver himself, automated the selection.",
  purpose="To weave arbitrarily complex patterns automatically by controlling which warp threads are raised on each pass.",
  features="A chain of punched cards; each card position corresponds to a hook; a needle either passes through a hole (lifting the thread) or is blocked; the chain can be changed to produce a different pattern without rebuilding the loom.",
  contribution="The first widely used programmable machine. It separated the <em>program</em> (the card chain) from the <em>machine</em>, an idea Charles Babbage explicitly borrowed for the Analytical Engine.",
  modern="Punched cards became the dominant input medium of early computing (Hollerith, IBM, FORTRAN decks). The stored-program concept and modern software/hardware separation descend directly from this principle.",
  img="jacquard.jpg",
  refs=[("Wikipedia — Jacquard machine","https://en.wikipedia.org/wiki/Jacquard_machine"),("Computer History Museum — Jacquard Loom","https://www.computerhistory.org/revolution/punched-cards/2/1")])

E(era="industrial", name="The Difference Engine", people="Charles Babbage",
  year="1822 (proposed); 1832 (demonstration section)", yearnote="design begun 1820; a working section demonstrated 1832; the full engine was never completed in his lifetime",
  background="Babbage was appalled by errors in the printed mathematical tables used for navigation and engineering, which were computed and copied by hand. He proposed a machine to compute and print them automatically.",
  purpose="To calculate polynomial functions by the method of finite differences and to typeset the results directly, eliminating human transcription error.",
  features="Thousands of precision gears and levers; automatic carry; a printing apparatus; designed to 20+ decimal places. The Swedish father-and-son team Georg and Edvard Scheutz built a working difference engine in 1853.",
  contribution="The first design for an automatic, error-free computing machine and a landmark in precision engineering. It established the ambition of automatic computation and printing.",
  modern="Babbage's design was proven correct when the Science Museum in London built Difference Engine No. 2 (1991–2000) to his original drawings. It stands as the origin of the idea that machines can produce trustworthy numerical output.",
  img="difference-engine.jpg",
  refs=[("Wikipedia — Difference engine","https://en.wikipedia.org/wiki/Difference_engine"),("Computer History Museum — Babbage","https://www.computerhistory.org/babbage/")])

E(era="industrial", name="The Analytical Engine", people="Charles Babbage",
  year="1837 (design); refined until 1871", yearnote="never built in his lifetime; a partial mill was assembled by his son Henry Babbage in 1910",
  background="Unsatisfied with the Difference Engine's single purpose, Babbage conceived a general-purpose machine that could be programmed to evaluate any formula — the first design for a true computer.",
  purpose="To perform any sequence of arithmetic operations under the control of a program supplied on punched cards, with intermediate results stored in memory.",
  features="A 'mill' (arithmetic unit), a 'store' (memory of 1,000 50-digit numbers), punched-card input, conditional branching, looping, and an output printer and card punch. It was to be entirely mechanical and steam-driven in conception.",
  contribution="The first complete architectural design of a general-purpose programmable computer, containing in principle every element of the modern machine: processor, memory, program, branching and I/O.",
  modern="Babbage's separation of mill and store is the direct ancestor of the CPU/memory split. Alan Turing and others cited the Analytical Engine as the conceptual forerunner of the electronic computer.",
  img="analytical-engine.jpg",
  refs=[("Wikipedia — Analytical engine","https://en.wikipedia.org/wiki/Analytical_engine"),("Computer History Museum — The Analytical Engine","https://www.computerhistory.org/babbage/engines/")])

E(era="industrial", name="Ada Lovelace's 'Notes' — the First Program", people="Ada Lovelace (Augusta Ada King, Countess of Lovelace)",
  year="1843", yearnote="published as translator's notes to Menabrea's account of the Analytical Engine",
  background="Lovelace translated an Italian account of Babbage's Analytical Engine and appended notes three times longer than the original. Working closely with Babbage, she grasped something he had not fully articulated: the machine could manipulate symbols, not just numbers.",
  purpose="To explain the Analytical Engine's operation and to demonstrate, step by step, how it could compute Bernoulli numbers.",
  features="The famous 'Note G' contains a complete algorithm with a loop and working variables — widely regarded as the first published computer program. She also discussed 'the science of operations' and the machine's potential for music and algebra.",
  contribution="Founded the idea of programming as a distinct intellectual activity, and of the computer as a general symbol-manipulating machine rather than a calculator.",
  modern="The Ada programming language is named for her; the U.S. Department of Defense standardised it in 1980. Her distinction between computation and mere calculation underpins all of software.",
  img="lovelace.jpg",
  refs=[("Wikipedia — Ada Lovelace","https://en.wikipedia.org/wiki/Ada_Lovelace"),("Fourmilab — Sketch of the Analytical Engine with Notes","https://www.fourmilab.ch/babbage/sketch.html")])

E(era="industrial", name="Boolean Algebra", people="George Boole",
  year="1847 (<em>The Mathematical Analysis of Logic</em>); 1854 (<em>An Investigation of the Laws of Thought</em>)",
  yearnote="formalised as a complete algebra of logic in 1854",
  background="Boole, a largely self-taught English mathematician, sought to express logical reasoning in the symbolic language of algebra, so that arguments could be manipulated and checked mechanically.",
  purpose="To reduce logic to algebraic operations on the values true and false, using AND, OR and NOT.",
  features="Two-valued variables; operators for conjunction, disjunction and negation; laws such as distributivity and De Morgan's theorems; a complete symbolic calculus of propositions.",
  contribution="Provided the mathematical system that, ninety years later, Claude Shannon showed could describe switching circuits — making Boolean algebra the theoretical foundation of all digital logic.",
  modern="Every logic gate, every conditional statement in software, every database query and every search filter is an application of Boolean algebra. It is the mathematics of the digital age.",
  img="boole.jpg",
  refs=[("Wikipedia — Boolean algebra","https://en.wikipedia.org/wiki/Boolean_algebra"),("Britannica — George Boole","https://www.britannica.com/biography/George-Boole")])

E(era="industrial", name="The Hollerith Tabulating Machine", people="Herman Hollerith; founded the Tabulating Machine Company (later IBM)",
  year="1890", yearnote="used for the 1890 U.S. Census; patents granted 1889",
  background="The 1880 U.S. Census took nearly eight years to tabulate, and officials feared the 1890 count would never finish. Hollerith, inspired by railway ticket punches, built a machine to read punched cards electrically.",
  purpose="To tabulate census data rapidly by sorting and counting cards according to punched holes.",
  features="Punched cards with a standard 80-column layout; spring-loaded pins that closed electrical circuits through holes in mercury cups; a sorting box and a counting dial; roughly 50–80 cards per minute.",
  contribution="The first large-scale data-processing system and the origin of the punched-card industry. Hollerith's company became the Computing-Tabulating-Recording Company, renamed IBM in 1924.",
  modern="Punched-card data processing dominated business computing until the 1970s. Hollerith's card format influenced early programming conventions (the 80-column line), and his company became the defining firm of the computer industry.",
  img="hollerith.jpg",
  refs=[("Wikipedia — Herman Hollerith","https://en.wikipedia.org/wiki/Herman_Hollerith"),("U.S. Census Bureau — Hollerith Tabulating Machine","https://www.census.gov/history/www/innovations/technology/hollerith_tabulating_machine.html")])

# ---------------- ERA 4: Theory ----------------
E(era="theory", name="The Turing Machine", people="Alan Turing",
  year="1936", yearnote="<em>On Computable Numbers, with an Application to the Entscheidungsproblem</em>",
  background="Turing, then 24, set out to answer David Hilbert's <em>Entscheidungsproblem</em>: is there a mechanical procedure to decide the truth of any mathematical statement? To answer it he first had to define 'mechanical procedure' precisely.",
  purpose="An abstract model of computation: a tape divided into cells, a read/write head, and a finite table of rules.",
  features="Unbounded tape as memory; a finite state control; simple read/write/move operations; the Universal Turing Machine can simulate any other Turing machine — the theoretical basis of the stored-program computer.",
  contribution="Founded theoretical computer science. It defined computability, proved the existence of uncomputable problems (the halting problem), and gave the Church–Turing thesis its canonical form.",
  modern="Turing machines remain the standard model for reasoning about algorithms and complexity (P vs NP, decidability). Turing's wartime work at Bletchley Park and his 1950 'Turing Test' paper shaped both computing and AI.",
  img="turing-machine.jpg",
  refs=[("Wikipedia — Turing machine","https://en.wikipedia.org/wiki/Turing_machine"),("Turing, A.M. (1936) — On Computable Numbers","https://www.cs.virginia.edu/~robins/Turing_Paper_1936.pdf")])

E(era="theory", name="Shannon's Switching Circuit Theory", people="Claude E. Shannon",
  year="1937 (master's thesis); 1938 (published)", yearnote="'A Symbolic Analysis of Relay and Switching Circuits'",
  background="As a 21-year-old MIT master's student, Shannon worked on the differential analyser and noticed that relay circuits obeyed the same algebra Boole had described ninety years earlier.",
  purpose="To analyse and design relay switching circuits using Boolean algebra, turning circuit design from an art into a mathematical discipline.",
  features="Relays mapped to Boolean variables; series connection to AND, parallel to OR, and normally-closed contacts to NOT; circuits could be simplified algebraically before being built.",
  contribution="Often called the most important master's thesis of the 20th century. It created digital circuit design as a formal engineering practice and made complex digital systems tractable.",
  modern="Every logic synthesis tool, every FPGA and every CPU datapath is designed using the principles Shannon set out. His later 1948 paper founded information theory, giving us the bit, entropy and channel capacity.",
  img="shannon.jpg",
  refs=[("Wikipedia — Claude Shannon","https://en.wikipedia.org/wiki/Claude_Shannon"),("MIT — A Symbolic Analysis of Relay and Switching Circuits","https://dspace.mit.edu/handle/1721.1/11173")])

# ---------------- ERA 5: First electronic computers ----------------
E(era="firstelectronic", name="The Z3", people="Konrad Zuse",
  year="1941", yearnote="completed in Berlin; destroyed in 1943; a replica was built in 1960",
  background="Working in his parents' Berlin apartment, civil engineer Konrad Zuse built a series of machines (Z1, Z2, Z3) using telephone relays, largely in isolation from Allied and American developments.",
  purpose="To perform engineering calculations automatically under program control.",
  features="About 2,000 relays; binary floating-point arithmetic; program read from punched film; 22-bit words; a clock frequency of roughly 5–10 Hz. It was the first fully automatic, program-controlled, digital computer to work.",
  contribution="The first working programmable digital computer, and the first to use binary floating-point arithmetic — the number format used by essentially every computer today.",
  modern="Zuse also designed Plankalkül, arguably the first high-level programming language (published 1948, implemented much later). His floating-point representation is the ancestor of IEEE 754.",
  img="z3.jpg",
  refs=[("Wikipedia — Z3 (computer)","https://en.wikipedia.org/wiki/Z3_(computer)"),("Computer History Museum — Konrad Zuse","https://www.computerhistory.org/revolution/birth-of-the-computer/4/83")])

E(era="firstelectronic", name="The Atanasoff–Berry Computer (ABC)", people="John Vincent Atanasoff and Clifford Berry",
  year="1942", yearnote="prototype operational at Iowa State; abandoned when both men left for war work",
  background="Atanasoff, frustrated by the slow mechanical calculators used for solving physics equations, drove to a roadside tavern in Illinois one night in 1937 and sketched the design of an electronic digital computer.",
  purpose="To solve systems of linear equations by Gaussian elimination.",
  features="First use of electronic vacuum tubes for digital computation; binary representation; regenerative capacitor memory (a rotating drum of capacitors); serial arithmetic; no stored program.",
  contribution="The first electronic digital computer, and the subject of the 1973 <em>Honeywell v. Sperry Rand</em> ruling that invalidated the ENIAC patent and named Atanasoff the inventor of the electronic digital computer.",
  modern="Its binary, electronic, regenerative-memory architecture anticipated the main line of computer development. The legal ruling made it a landmark in the history of intellectual property in computing.",
  img="abc.jpg",
  refs=[("Wikipedia — Atanasoff–Berry computer","https://en.wikipedia.org/wiki/Atanasoff%E2%80%93Berry_computer"),("Iowa State University — The ABC","https://www.cs.iastate.edu/abc")])

E(era="firstelectronic", name="Colossus", people="Tommy Flowers and the Post Office Research Station, for Bletchley Park",
  year="1943 (Mk 1); 1944 (Mk 2)", yearnote="first Colossus operational December 1943; ten machines by 1945",
  background="Breaking the German Lorenz cipher required testing huge numbers of possible wheel settings. Existing electromechanical machines were too slow, so engineer Tommy Flowers proposed an all-electronic valve-based machine — against strong official scepticism.",
  purpose="To perform high-speed statistical and logical analysis of intercepted cipher text to find Lorenz key settings.",
  features="1,500–2,400 vacuum tubes; 5,000 characters per second paper tape reading; programmable by plugs and switches rather than a stored program; parallel arithmetic.",
  contribution="The first large-scale electronic digital computer, and a decisive contributor to Allied intelligence in 1944–45. It proved that thousands of valves could run reliably.",
  modern="Colossus demonstrated the feasibility of large electronic digital systems and pioneered the use of electronics for data processing. Its story is central to the founding of modern cryptography and to Bletchley Park's legacy.",
  img="colossus.jpg",
  refs=[("Wikipedia — Colossus computer","https://en.wikipedia.org/wiki/Colossus_computer"),("The National Museum of Computing — Colossus","https://www.tnmoc.org/colossus")])

E(era="firstelectronic", name="The Harvard Mark I (ASCC)", people="Howard Aiken, with IBM engineers (Clair Lake, Benjamin Durfee, Francis Hamilton)",
  year="1944", yearnote="dedicated at Harvard in August 1944; in service until 1959",
  background="Aiken, a Harvard physicist, wanted a machine to handle the long numerical computations in his doctoral work. IBM, seeking prestige, built his design at its Endicott plant.",
  purpose="To perform long sequences of arithmetic operations automatically, following instructions on punched paper tape.",
  features="51 feet long, 8 feet high, weighing 5 tons; 765,000 electromechanical parts; 72 storage registers of 23 digits; decimal arithmetic; instructions on a 24-channel punched paper tape loop.",
  contribution="The first large-scale automatic digital computer in the United States, and a workhorse for wartime and postwar science — including computations for the Manhattan Project and early Navy work.",
  modern="The Mark I established the model of a general-purpose, program-driven computing service for science, and trained a generation of programmers. Grace Hopper began her computing career programming it.",
  img="mark1.jpg",
  refs=[("Wikipedia — Harvard Mark I","https://en.wikipedia.org/wiki/Harvard_Mark_I"),("IBM — The Harvard Mark I","https://www.ibm.com/history/harvard-mark-i")])

E(era="firstelectronic", name="ENIAC", people="J. Presper Eckert and John Mauchly, University of Pennsylvania",
  year="1945 (completed); 1946 (public announcement)", yearnote="operational December 1945; unveiled February 1946",
  background="The U.S. Army's Ballistic Research Laboratory needed firing tables computed far faster than human 'computers' could manage. The Moore School of Electrical Engineering won the contract in 1943.",
  purpose="To compute artillery firing tables, and later to perform calculations for the hydrogen bomb.",
  features="17,468 vacuum tubes, 70,000 resistors, 10,000 capacitors, 5 million hand-soldered joints; 30 tons; 150 kilowatts; 5,000 additions per second; programmed by physically rewiring plugboards and setting switches.",
  contribution="The first general-purpose electronic digital computer, and the machine that convinced the world electronics was the future of computing. Its reprogramming difficulty directly motivated the stored-program design.",
  modern="ENIAC's six women programmers — Kay McNulty, Betty Jennings, Betty Snyder, Marlyn Wescoff, Fran Bilas and Ruth Lichterman — are now recognised as pioneers of software. The machine's architecture influenced the design of its successors.",
  img="eniac.jpg",
  refs=[("Wikipedia — ENIAC","https://en.wikipedia.org/wiki/ENIAC"),("Computer History Museum — ENIAC","https://www.computerhistory.org/revolution/birth-of-the-computer/4/78")])

E(era="firstelectronic", name="The Stored-Program Architecture (von Neumann Architecture)", people="John von Neumann, with John Eckert, John Mauchly and Arthur Burks",
  year="1945", yearnote="<em>First Draft of a Report on the EDVAC</em>, June 1945",
  background="ENIAC's plugboard programming was slow and error-prone. The Moore School group discussed storing instructions in memory alongside data; von Neumann wrote up the design in a widely circulated draft report.",
  purpose="To define a computer in which both instructions and data reside in the same addressable memory, so a program can be loaded and changed without rewiring.",
  features="A processing unit, a control unit, a memory, and input/output; sequential execution of instructions fetched from memory; a program counter; a single memory space for code and data.",
  contribution="The architectural blueprint of essentially every computer built since — the reason software can be written, distributed and run on general-purpose hardware.",
  modern="The 'von Neumann bottleneck' (shared bus between CPU and memory) still shapes processor design, from caches to the current interest in near-memory and in-memory computing.",
  img="von-neumann.jpg",
  refs=[("Wikipedia — Von Neumann architecture","https://en.wikipedia.org/wiki/Von_Neumann_architecture"),("Stanford — First Draft of a Report on the EDVAC","https://web.stanford.edu/class/cs101/edvac.pdf")])

E(era="firstelectronic", name="The Manchester Baby (SSEM)", people="Frederic C. Williams, Tom Kilburn and Geoff Tootill, University of Manchester",
  year="1948", yearnote="first program run 21 June 1948",
  background="The Manchester group had developed the Williams–Kilburn cathode-ray-tube memory. To test it they built the smallest computer that could use it — and in doing so created the first machine to run a program from electronic memory.",
  purpose="To test the CRT store by running a real stored program.",
  features="32 words of 32-bit memory in a Williams tube; a simple accumulator; the first program found the highest factor of 2^18, running for 52 minutes and executing 3.5 million instructions.",
  contribution="The first working stored-program computer — the moment the von Neumann design became real hardware.",
  modern="The Baby's successor, the Manchester Mark 1, led to the Ferranti Mark 1, the first commercially available general-purpose computer. Manchester remains a major centre of computer science.",
  img="manchester-baby.jpg",
  refs=[("Wikipedia — Manchester Baby","https://en.wikipedia.org/wiki/Manchester_Baby"),("Computer History Museum — Manchester Baby","https://www.computerhistory.org/revolution/birth-of-the-computer/4/92")])

E(era="firstelectronic", name="EDSAC", people="Maurice Wilkes and the Cambridge Mathematical Laboratory",
  year="1949", yearnote="first program run 6 May 1949",
  background="Wilkes attended the Moore School lectures in 1946 and returned to Cambridge determined to build a practical stored-program machine using proven mercury delay-line memory.",
  purpose="To provide a working computing service for Cambridge researchers.",
  features="Mercury delay-line memory of 512 35-bit words; a bootstrap loader; an initial orders table; a library of subroutines — the first practical programming environment.",
  contribution="The first practical, fully operational stored-program computer, and the birthplace of the subroutine library and of 'programming' as a working practice.",
  modern="EDSAC's subroutine library is the ancestor of every software library and package manager. Wilkes received the Turing Award in 1967 for his work.",
  img="edsac.jpg",
  refs=[("Wikipedia — EDSAC","https://en.wikipedia.org/wiki/EDSAC"),("Computer History Museum — EDSAC","https://www.computerhistory.org/revolution/birth-of-the-computer/4/96")])

E(era="firstelectronic", name="The Transistor", people="John Bardeen, Walter Brattain and William Shockley, Bell Labs",
  year="1947 (invented); 1948 (announced)", yearnote="point-contact transistor demonstrated 23 December 1947; Nobel Prize 1956",
  background="Bell Labs needed to replace fragile, power-hungry, heat-generating vacuum tubes in the telephone network. A solid-state amplifier had been a goal since the 1930s.",
  purpose="To amplify and switch electrical signals using a semiconductor instead of a vacuum tube.",
  features="The first point-contact transistor used germanium and two gold contacts; the later junction transistor (1951) was more robust and manufacturable; far smaller, cooler, more reliable and less power-hungry than valves.",
  contribution="The single most important invention of the 20th century for computing. It made modern electronics possible and earned the 1956 Nobel Prize in Physics.",
  modern="Transistors are the fundamental building block of all digital electronics. Modern chips contain tens of billions of them; the industry's entire trajectory is described by Moore's Law.",
  img="transistor.jpg",
  refs=[("Wikipedia — Transistor","https://en.wikipedia.org/wiki/Transistor"),("Nobel Prize — The Transistor","https://www.nobelprize.org/prizes/physics/1956/summary/")])

E(era="firstelectronic", name="UNIVAC I", people="J. Presper Eckert and John Mauchly; Eckert–Mauchly Computer Corporation (later Remington Rand)",
  year="1951", yearnote="delivered to the U.S. Census Bureau in March 1951",
  background="Eckert and Mauchly left the Moore School to build a commercial computer. After financial difficulties their company was bought by Remington Rand, which completed and sold the machine.",
  purpose="To process large volumes of business and government data — initially the 1950 census.",
  features="5,200 vacuum tubes; mercury delay-line memory of 1,000 words; magnetic tape input/output (a first); 2.25 MHz clock; about 1,000 operations per second; a console typewriter.",
  contribution="The first commercial computer produced in the United States, and the machine that brought computing into business, government and — famously — television election forecasting in 1952.",
  modern="UNIVAC established the commercial computer industry and the idea of the computer as a data-processing appliance rather than a scientific instrument.",
  img="univac.jpg",
  refs=[("Wikipedia — UNIVAC I","https://en.wikipedia.org/wiki/UNIVAC_I"),("Computer History Museum — UNIVAC","https://www.computerhistory.org/revolution/birth-of-the-computer/4/100")])

E(era="firstelectronic", name="Magnetic Core Memory", people="Jay Forrester and team, MIT Whirlwind project",
  year="1953", yearnote="patented 1951; operational in Whirlwind 1953; dominant until the mid-1970s",
  background="Whirlwind needed fast, reliable, random-access memory for real-time flight simulation. Williams tubes and delay lines were too slow and unreliable.",
  purpose="To store binary data as the direction of magnetisation of tiny ferrite rings.",
  features="A grid of wires threaded through ferrite cores; each core stores one bit; non-volatile when power is off; random access; cycle times of a few microseconds.",
  contribution="The first practical random-access memory, and the technology that made the stored-program computer genuinely useful. It was the standard main memory for two decades.",
  modern="Core memory gave us the term 'core dump' and the mental model of memory as an addressable array. It was displaced by semiconductor DRAM in the 1970s but its architecture lives on.",
  img="core-memory.jpg",
  refs=[("Wikipedia — Magnetic-core memory","https://en.wikipedia.org/wiki/Magnetic-core_memory"),("Computer History Museum — Core Memory","https://www.computerhistory.org/revolution/memory-storage/8/253")])

E(era="firstelectronic", name="The First Compiler (A-0)", people="Grace Hopper",
  year="1952", yearnote="A-0 system for UNIVAC I; the term 'compiler' coined in this period",
  background="Hopper, a U.S. Navy officer and mathematician, was convinced that programming in machine code was unnecessarily difficult and that computers could translate human-readable notation into machine instructions.",
  purpose="To translate a symbolic mathematical notation into machine code automatically.",
  features="A-0 converted symbolic mathematical code into machine instructions; it was a loader/linker as much as a translator; it introduced the idea of a library of reusable routines.",
  contribution="Founded the field of automatic programming and led directly to COBOL. Hopper's insistence that programs be written in English-like notation changed who could program computers.",
  modern="Every programming language in use today depends on compilers and interpreters descended from this idea. Hopper received the Presidential Medal of Freedom in 2016.",
  img="hopper.jpg",
  refs=[("Wikipedia — Grace Hopper","https://en.wikipedia.org/wiki/Grace_Hopper"),("Computer History Museum — Grace Hopper","https://www.computerhistory.org/revolution/programming-languages/12/301")])
