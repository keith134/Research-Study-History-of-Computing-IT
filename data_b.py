# -*- coding: utf-8 -*-
from data_a import ENTRIES, E

# ---------------- ERA 6: Languages & mainframes ----------------
E(era="mainframe", name="FORTRAN", people="John Backus and an IBM team",
  year="1957", yearnote="first compiler delivered April 1957; FORTRAN II in 1958",
  background="By the mid-1950s programming was done in assembly, and sceptics believed high-level languages could never match hand-written code. Backus's team at IBM set out to prove otherwise for scientific computing.",
  purpose="To let scientists write mathematical formulas in familiar notation and have the computer translate them efficiently.",
  features="Arithmetic expressions, DO loops, formatted I/O, subroutines, and a compiler that produced code competitive with hand assembly. FORTRAN 77 and later Fortran 90+ added modern constructs.",
  contribution="The first widely adopted high-level programming language, and the proof that compiled code could be efficient. It established the compiler as a practical tool.",
  modern="Fortran remains in use for numerical weather prediction, computational physics and high-performance computing, and its array syntax influenced MATLAB, NumPy and Julia.",
  img="fortran.jpg",
  refs=[("Wikipedia — Fortran","https://en.wikipedia.org/wiki/Fortran"),("Computer History Museum — FORTRAN","https://www.computerhistory.org/revolution/programming-languages/12/303")])

E(era="mainframe", name="The Integrated Circuit", people="Jack Kilby (Texas Instruments) and Robert Noyce (Fairchild Semiconductor)",
  year="1958 (Kilby); 1959 (Noyce's silicon version)", yearnote="Kilby demonstrated a germanium phase-shift oscillator in September 1958; Noyce's planar process patent filed July 1959; Nobel Prize 2000",
  background="The 'tyranny of numbers': as circuits grew, wiring thousands of discrete components by hand became impossible. Kilby, a new TI employee working alone while most colleagues were on holiday, built the first monolithic circuit.",
  purpose="To fabricate many transistors, resistors and capacitors on a single piece of semiconductor, eliminating hand wiring.",
  features="Kilby's device used germanium with gold wire bonds; Noyce's used silicon with a planar process and aluminium interconnect — the approach that proved manufacturable. Both solved the interconnection problem.",
  contribution="The invention that made modern electronics economically possible. It allowed exponential growth in circuit complexity and led directly to the microprocessor.",
  modern="Every chip — CPU, GPU, memory, sensor, radio — is an integrated circuit. The IC is the physical basis of the digital economy.",
  img="ic.jpg",
  refs=[("Wikipedia — Integrated circuit","https://en.wikipedia.org/wiki/Integrated_circuit"),("Nobel Prize — Jack Kilby","https://www.nobelprize.org/prizes/physics/2000/summary/")])

E(era="mainframe", name="COBOL", people="CODASYL committee, with major contributions from Grace Hopper and Mary Hawes",
  year="1959 (specification); 1960 (first implementations)", yearnote="CODASYL formed May 1959; COBOL-60 standard published 1960",
  background="Business and government agencies each had their own machine-specific languages, making programs non-portable. A U.S. Department of Defense initiative brought industry and academia together to define a common business language.",
  purpose="To express business data processing — records, files, reports — in English-like syntax readable by managers as well as programmers.",
  features="Verbose English-like statements (ADD, MOVE, PERFORM), a DATA DIVISION describing record layouts, strong file handling, and remarkable portability across manufacturers.",
  contribution="The first language standardised across an industry, and the workhorse of business computing for six decades. It proved that portability and readability were achievable goals.",
  modern="Hundreds of billions of lines of COBOL still run banking, insurance and government systems; modernisation of COBOL estates is a major industry concern.",
  img="cobol.jpg",
  refs=[("Wikipedia — COBOL","https://en.wikipedia.org/wiki/COBOL"),("Computer History Museum — COBOL","https://www.computerhistory.org/revolution/programming-languages/12/307")])

E(era="mainframe", name="LISP", people="John McCarthy, MIT",
  year="1958 (design); 1960 (published implementation)", yearnote="'Recursive Functions of Symbolic Expressions' published in <em>Communications of the ACM</em>, 1960",
  background="McCarthy, working on AI, needed a language for manipulating symbols rather than numbers. He drew on Alonzo Church's lambda calculus and invented garbage collection to manage memory automatically.",
  purpose="To support symbolic computation, recursion and dynamic program construction for artificial intelligence research.",
  features="S-expressions and prefix notation; first-class functions; recursion as the primary control structure; automatic garbage collection; homoiconicity (code as data); the REPL.",
  contribution="The second-oldest high-level language still in use, and the source of many ideas now standard: garbage collection, tree data structures, conditional expressions, and functional programming.",
  modern="Lisp ideas permeate modern languages — Clojure, Scheme, JavaScript's functional features, and the macro systems of Rust and Julia. Garbage collection is now universal.",
  img="lisp.jpg",
  refs=[("Wikipedia — Lisp","https://en.wikipedia.org/wiki/Lisp_(programming_language)"),("John McCarthy — Recursive Functions of Symbolic Expressions","http://www-formal.stanford.edu/jmc/recursive.html")])

E(era="mainframe", name="IBM System/360", people="IBM, led by Gene Amdahl, Fred Brooks and Bob Evans",
  year="1964", yearnote="announced 7 April 1964; first models shipped 1965",
  background="IBM's product line was a fragmented set of incompatible machines, each with its own software. Customers faced costly rewrites when upgrading. IBM bet the company — around $5 billion — on a single compatible family.",
  purpose="To provide a single architecture spanning small to large machines, so that software and peripherals would work across the range.",
  features="A common instruction set architecture across models; 8-bit bytes (establishing the byte as the standard unit); EBCDIC character encoding; a family of operating systems (OS/360); microcode for compatibility.",
  contribution="The first computer family with a unified architecture, and the origin of the idea of an instruction set architecture as a durable contract between hardware and software. It made IBM the dominant force in computing for two decades.",
  modern="System/360's descendants (z/Architecture) still run the world's banking and airline reservation systems. Fred Brooks's <em>The Mythical Man-Month</em> was written from the experience of OS/360.",
  img="system360.jpg",
  refs=[("Wikipedia — IBM System/360","https://en.wikipedia.org/wiki/IBM_System/360"),("IBM — System/360 Announcement","https://www.ibm.com/history/system-360")])

E(era="mainframe", name="ASCII", people="American Standards Association X3.2 committee, led by Robert Bemer",
  year="1963 (published); 1968 (revised standard)", yearnote="ASA X3.4-1963; ANSI X3.4-1968",
  background="Each manufacturer used its own character code, so text could not move between machines. A common code was needed for the emerging data communications industry.",
  purpose="To define a standard 7-bit code for letters, digits, punctuation and control characters.",
  features="128 code points; 7 data bits plus an optional parity bit; control characters (CR, LF, TAB, ESC); a deliberate ordering that makes case conversion and digit arithmetic easy.",
  contribution="The first widely adopted character encoding, and a precondition for interoperable text, programming languages and networks.",
  modern="ASCII is the foundation of Unicode's first 128 code points and of UTF-8, which encodes all of the world's writing systems while remaining ASCII-compatible. Every text file, URL and source code file still rests on it.",
  img="ascii.jpg",
  refs=[("Wikipedia — ASCII","https://en.wikipedia.org/wiki/ASCII"),("ANSI — X3.4 Character Set","https://webstore.ansi.org/standards/incits/incitsx41986")])

E(era="mainframe", name="The Computer Mouse and the Graphical User Interface", people="Douglas Engelbart and the Augmentation Research Center, SRI",
  year="1964 (mouse invented); 1968 (public demonstration)", yearnote="patent filed 1967, granted 1970; the 'Mother of All Demos' 9 December 1968",
  background="Engelbart believed computers should augment human intellect rather than merely compute. His team built an interactive system — NLS — and needed a pointing device better than a light pen.",
  purpose="To let a user point at and manipulate objects on a screen directly.",
  features="A wooden shell with two metal wheels at right angles tracking X and Y motion; a single button; used with a bitmapped display, windows, hypertext links, and collaborative editing in NLS.",
  contribution="Introduced the mouse and, in the 1968 demo, virtually the entire modern interactive computing paradigm: windows, hypertext, video conferencing, collaborative editing and outline processing.",
  modern="The mouse remained the dominant pointing device for four decades; its descendants include trackpads, touchscreens and styluses. The GUI it enabled is the interface of every desktop and phone.",
  img="mouse.jpg",
  refs=[("Wikipedia — Computer mouse","https://en.wikipedia.org/wiki/Computer_mouse"),("Doug Engelbart Institute — The Mother of All Demos","https://www.dougengelbart.org/content/view/209/")])

E(era="mainframe", name="ARPANET", people="ARPA/IPTO, with Lawrence Roberts, Bob Taylor, Leonard Kleinrock, Vint Cerf and Bob Kahn",
  year="1969", yearnote="first message 29 October 1969 between UCLA and SRI; first packet-switched network",
  background="The Advanced Research Projects Agency wanted to connect its funded research computers so researchers could share resources. Paul Baran and Donald Davies had independently proposed packet switching in the early 1960s.",
  purpose="To link dissimilar computers into a survivable, decentralised network.",
  features="Packet switching; Interface Message Processors (IMPs) built by BBN; the NCP protocol; the first four nodes were UCLA, SRI, UC Santa Barbara and the University of Utah.",
  contribution="The direct ancestor of the Internet. It proved packet switching worked at scale and created the community and protocols that became the Internet.",
  modern="ARPANET's 1983 switch to TCP/IP is regarded as the birth of the Internet. Every online service descends from this network.",
  img="arpanet.jpg",
  refs=[("Wikipedia — ARPANET","https://en.wikipedia.org/wiki/ARPANET"),("Internet Society — Brief History of the Internet","https://www.internetsociety.org/internet/history-internet/brief-history-internet/")])

E(era="mainframe", name="UNIX", people="Ken Thompson, Dennis Ritchie, Brian Kernighan and others at Bell Labs",
  year="1969 (development); 1971 (first edition manual)", yearnote="developed from 1969 on a PDP-7; rewritten in C in 1973",
  background="After Bell Labs withdrew from the Multics project, Thompson and Ritchie wanted to keep a comfortable interactive environment. Thompson wrote a small operating system on an unused PDP-7.",
  purpose="To provide a simple, portable, multi-user, multitasking operating system for programmers.",
  features="A hierarchical file system; the 'everything is a file' abstraction; small composable tools connected by pipes; a shell; written in C so it could be ported to new hardware; a permissive licence that spread it to universities.",
  contribution="The most influential operating system ever written. Its design philosophy — small tools, text streams, composability — shaped software engineering, and its source availability seeded the open-source movement.",
  modern="Linux, macOS, Android and iOS all descend from UNIX. POSIX standards, the shell, pipes and the C library are direct inheritances.",
  img="unix.jpg",
  refs=[("Wikipedia — Unix","https://en.wikipedia.org/wiki/Unix"),("Bell Labs — The Creation of the UNIX Operating System","https://www.bell-labs.com/usr/dmr/www/hist.html")])

E(era="mainframe", name="The C Programming Language", people="Dennis Ritchie, Bell Labs",
  year="1972", yearnote="developed 1969–1973; <em>The C Programming Language</em> published 1978",
  background="Ritchie needed a language powerful enough to write the UNIX kernel while remaining portable across machines. He extended Thompson's B language with types and structures.",
  purpose="To provide a small, efficient, portable systems programming language.",
  features="Pointers and direct memory access; structured control flow; a small core language with a standard library; close mapping to machine instructions; the preprocessor.",
  contribution="The language in which UNIX was rewritten, making portability real. Its syntax and semantics became the common ancestor of most modern languages.",
  modern="C remains one of the most used languages, underpinning operating system kernels, embedded systems, databases and language runtimes. C++, Java, C#, JavaScript, Go and Rust all borrow its syntax.",
  img="c-lang.jpg",
  refs=[("Wikipedia — C (programming language)","https://en.wikipedia.org/wiki/C_(programming_language)"),("Bell Labs — The Development of the C Language","https://www.bell-labs.com/usr/dmr/www/chist.html")])

E(era="mainframe", name="The Relational Database Model", people="Edgar F. Codd, IBM",
  year="1970", yearnote="'A Relational Model of Data for Large Shared Data Banks', <em>Communications of the ACM</em>",
  background="Codd, a mathematician at IBM's San Jose research lab, was frustrated that existing database systems forced applications to know the physical storage layout. He applied set theory and predicate logic to data management.",
  purpose="To store data in simple tables (relations) and query it declaratively, independent of physical storage.",
  features="Relations (tables) of tuples (rows); primary and foreign keys; normalisation to remove redundancy; relational algebra as the query foundation; data independence.",
  contribution="The theoretical foundation of the modern database industry, and the reason data can be queried declaratively rather than navigated procedurally.",
  modern="Oracle, SQL Server, PostgreSQL, MySQL and SQLite are all relational systems. Even NoSQL systems have adopted SQL-like query languages, and Codd's normalisation theory is still taught.",
  img="relational-db.jpg",
  refs=[("Wikipedia — Relational model","https://en.wikipedia.org/wiki/Relational_model"),("ACM — A Relational Model of Data (Codd, 1970)","https://dl.acm.org/doi/10.1145/362384.362685")])

E(era="mainframe", name="SQL", people="Donald Chamberlin and Raymond Boyce, IBM",
  year="1974 (SEQUEL); 1986 (ANSI standard)", yearnote="SEQUEL defined 1974; renamed SQL; ANSI standard 1986, ISO 1987",
  background="Codd's relational model needed a practical query language. Chamberlin and Boyce at IBM's San Jose lab designed SEQUEL for the System R prototype.",
  purpose="To let users retrieve and manipulate relational data with declarative statements rather than procedural code.",
  features="SELECT–FROM–WHERE structure; joins, aggregates, subqueries; data definition and manipulation in one language; declarative — the optimiser decides how to execute.",
  contribution="The standard language of data, and the interface through which most of the world's business data is accessed. It made the relational model usable by non-specialists.",
  modern="SQL remains the lingua franca of data engineering and analytics, and is now embedded in data warehouses, streaming engines and even AI tooling.",
  img="sql.jpg",
  refs=[("Wikipedia — SQL","https://en.wikipedia.org/wiki/SQL"),("IBM — History of SQL","https://www.ibm.com/think/topics/sql")])

# ---------------- ERA 7: Microprocessor & PC ----------------
E(era="micro", name="The Intel 4004 Microprocessor", people="Intel — Federico Faggin, Ted Hoff, Stanley Mazor and Masatoshi Shima",
  year="1971", yearnote="announced November 1971; first commercial single-chip CPU",
  background="Japanese calculator maker Busicom needed a chip set for a new calculator. Intel's Ted Hoff proposed a general-purpose processor instead of custom logic; Federico Faggin's silicon-gate technology made it buildable on one chip.",
  purpose="To perform arithmetic and logic as a programmable general-purpose processor on a single chip.",
  features="2,300 transistors; 4-bit architecture; 740 kHz clock; 12-bit addressing; a 4-bit bus; 16 instructions; fabricated on a 10 µm process.",
  contribution="The first commercially available microprocessor. It put a complete CPU on a chip and launched the microelectronics era of computing.",
  modern="Every processor today — from a smartwatch to a data-centre GPU — descends from this idea. The 4004's 50th anniversary in 2021 was marked as the birth of the microprocessor age.",
  img="intel4004.jpg",
  refs=[("Wikipedia — Intel 4004","https://en.wikipedia.org/wiki/Intel_4004"),("Intel — The Story of the 4004","https://www.intel.com/content/www/us/en/history/museum-story-of-intel-4004.html")])

E(era="micro", name="The Xerox Alto", people="Xerox PARC — Alan Kay, Butler Lampson, Chuck Thacker and colleagues",
  year="1973", yearnote="first Alto built April 1973; never sold commercially",
  background="Xerox's Palo Alto Research Center was founded in 1970 to explore the 'office of the future'. Alan Kay's Dynabook vision and the PARC team's work produced a personal computer a decade ahead of its time.",
  purpose="To be a personal workstation for research, with a graphical interface and networking.",
  features="The first computer with a bitmapped display and a GUI (windows, icons, menus, overlapping windows); a mouse; Ethernet networking; WYSIWYG text editing and the Bravo editor; Smalltalk and the first object-oriented environment; laser printing.",
  contribution="The prototype for essentially every personal computer interface since. Apple's Macintosh, Microsoft Windows and the modern desktop all trace their lineage to the Alto.",
  modern="The Alto's ideas — GUI, mouse, Ethernet, WYSIWYG, object-oriented programming — are the foundation of modern personal computing. Xerox's failure to commercialise them is a classic business case study.",
  img="alto.jpg",
  refs=[("Wikipedia — Xerox Alto","https://en.wikipedia.org/wiki/Xerox_Alto"),("Computer History Museum — Xerox Alto","https://www.computerhistory.org/revolution/personal-computers/17/301")])

E(era="micro", name="Ethernet", people="Robert Metcalfe and David Boggs, Xerox PARC",
  year="1973 (invented); 1980 (DIX standard)", yearnote="memo May 1973; IEEE 802.3 standard 1983",
  background="Metcalfe was asked to connect the Alto workstations to a laser printer. He adapted the ALOHAnet radio protocol to a shared cable and named it after the 'luminiferous ether'.",
  purpose="To connect many computers over a shared local cable at high speed.",
  features="Carrier sense multiple access with collision detection (CSMA/CD); a shared bus; 2.94 Mbps originally, later 10 Mbps and beyond; a simple frame format that has survived to today.",
  contribution="The dominant local-area networking standard, and the technology that made office and campus networking practical.",
  modern="Ethernet evolved to 100 Mbps, 1 Gbps, 10/40/100/400 Gbps and beyond, and remains the backbone of data centres and the Internet's physical infrastructure.",
  img="ethernet.jpg",
  refs=[("Wikipedia — Ethernet","https://en.wikipedia.org/wiki/Ethernet"),("Computer History Museum — Ethernet","https://www.computerhistory.org/revolution/networking/19/314")])

E(era="micro", name="The Altair 8800", people="Ed Roberts and MITS",
  year="1975", yearnote="featured on the January 1975 cover of <em>Popular Electronics</em>",
  background="Micro Instrumentation and Telemetry Systems built calculator kits. Roberts designed a computer around the Intel 8080 to revive the company, and <em>Popular Electronics</em> needed a project for its January cover.",
  purpose="To sell an affordable build-it-yourself microcomputer to hobbyists.",
  features="Intel 8080A at 2 MHz; 256 bytes of RAM expandable; front-panel toggle switches and LEDs for input and output; S-100 bus; sold as a kit for $397 or assembled for $498.",
  contribution="The machine that sparked the personal computer revolution. It sold thousands and created the hobbyist market from which Apple, Microsoft and countless others emerged.",
  modern="Bill Gates and Paul Allen wrote a BASIC interpreter for the Altair, founding Microsoft. The S-100 bus became an industry standard, and the Altair is the symbolic start of the PC era.",
  img="altair.jpg",
  refs=[("Wikipedia — Altair 8800","https://en.wikipedia.org/wiki/Altair_8800"),("Computer History Museum — Altair 8800","https://www.computerhistory.org/revolution/personal-computers/17/297")])

E(era="micro", name="The Apple II", people="Steve Wozniak and Steve Jobs, Apple Computer",
  year="1977", yearnote="introduced at the West Coast Computer Faire, April 1977",
  background="Wozniak's Apple I was a bare board for hobbyists. The Apple II was designed as a complete, finished consumer product — with a case, keyboard, colour graphics and expansion slots.",
  purpose="To bring a usable personal computer to homes, schools and small businesses.",
  features="MOS 6502 at 1 MHz; colour graphics; built-in BASIC; a plastic case with integrated keyboard; eight expansion slots; a cassette interface and later floppy drives; the first spreadsheet (VisiCalc) ran on it.",
  contribution="The first mass-market personal computer and the machine that made Apple a major company. VisiCalc made the Apple II a business tool and demonstrated the 'killer app' concept.",
  modern="The Apple II line sold around six million units and remained in schools into the 1990s. Its design philosophy — an integrated, friendly appliance — still defines Apple products.",
  img="apple2.jpg",
  refs=[("Wikipedia — Apple II","https://en.wikipedia.org/wiki/Apple_II"),("Computer History Museum — Apple II","https://www.computerhistory.org/revolution/personal-computers/17/303")])

E(era="micro", name="VisiCalc", people="Dan Bricklin and Bob Frankston",
  year="1979", yearnote="released for the Apple II in October 1979",
  background="Bricklin, a Harvard MBA student, watched a professor draw a table on a blackboard and erase and recompute a cell — and imagined the recalculation happening automatically.",
  purpose="To provide an electronic spreadsheet in which changing one cell automatically recalculates all dependent cells.",
  features="A grid of cells with formulas; automatic recalculation; relative and absolute references; what-you-see-is-what-you-get display; 254 rows by 63 columns on the Apple II.",
  contribution="The first killer application of personal computing. It turned the microcomputer from a hobbyist toy into an indispensable business tool and drove Apple II and later IBM PC sales.",
  modern="Every spreadsheet — Excel, Google Sheets, LibreOffice Calc — descends from VisiCalc. The spreadsheet remains the most widely used data-analysis tool in the world.",
  img="visicalc.jpg",
  refs=[("Wikipedia — VisiCalc","https://en.wikipedia.org/wiki/VisiCalc"),("Computer History Museum — VisiCalc","https://www.computerhistory.org/revolution/personal-computers/17/305")])

E(era="micro", name="The IBM Personal Computer", people="IBM, led by Don Estridge; Microsoft supplied the operating system",
  year="1981", yearnote="announced 12 August 1981",
  background="IBM's mainframe business was being eroded by microcomputers. A skunkworks team in Boca Raton built a machine in a year using off-the-shelf parts and an open architecture.",
  purpose="To give IBM a credible entry into the personal computer market quickly.",
  features="Intel 8088 at 4.77 MHz; 16–64 KB RAM; IBM PC-DOS (licensed from Microsoft); an open architecture with published specifications and expansion slots; a ROM BIOS.",
  contribution="Established the 'IBM-compatible' standard and legitimised the PC in business. Crucially, IBM's decision to license DOS non-exclusively and use open hardware let clones flourish — and made Microsoft the industry's dominant software company.",
  modern="The PC architecture defined the Wintel platform that dominated personal computing for decades. The open-clone dynamic it created is a foundational lesson in platform economics.",
  img="ibm-pc.jpg",
  refs=[("Wikipedia — IBM Personal Computer","https://en.wikipedia.org/wiki/IBM_Personal_Computer"),("IBM — The IBM PC","https://www.ibm.com/history/ibm-pc")])

E(era="micro", name="TCP/IP", people="Vint Cerf and Bob Kahn",
  year="1974 (paper); 1983 (ARPANET adoption)", yearnote="'A Protocol for Packet Network Intercommunication' 1974; flag-day switch 1 January 1983",
  background="ARPANET, SATNET and packet radio were separate networks with different protocols. DARPA funded Cerf and Kahn to design an internetwork protocol that could join them.",
  purpose="To interconnect heterogeneous networks into a single 'network of networks' with reliable end-to-end delivery.",
  features="A layered model; IP for addressing and routing packets; TCP for reliable, ordered, connection-oriented delivery; the end-to-end principle; a simple, stateless network core.",
  contribution="The protocol suite of the Internet. Its design — simple network, intelligent endpoints — allowed the Internet to scale from four nodes to billions of devices.",
  modern="Every web request, email, video call and API call runs over TCP/IP. IPv6 extends the addressing scheme to accommodate the Internet of Things.",
  img="tcpip.jpg",
  refs=[("Wikipedia — Internet protocol suite","https://en.wikipedia.org/wiki/Internet_protocol_suite"),("Internet Society — Brief History of the Internet","https://www.internetsociety.org/internet/history-internet/brief-history-internet/")])

E(era="micro", name="The Macintosh", people="Apple Computer — Steve Jobs, Jef Raskin, Andy Hertzfeld, Bill Atkinson and team",
  year="1984", yearnote="announced 24 January 1984",
  background="After visiting Xerox PARC, Steve Jobs redirected the Lisa and Macintosh projects toward a graphical interface. The Macintosh was conceived as a computer for 'the rest of us'.",
  purpose="To make computing accessible to non-technical people through a graphical, mouse-driven interface.",
  features="Motorola 68000 at 7.8 MHz; 128 KB RAM; a 9-inch 512×342 bitmapped monochrome display; a mouse; the first mass-market GUI with icons, windows and pull-down menus; the 3.5-inch floppy; desktop publishing with the LaserWriter and PageMaker.",
  contribution="Brought the GUI to a mass audience and established the template for personal computing interfaces. It also pioneered desktop publishing.",
  modern="The Macintosh's interface conventions — menus, icons, drag-and-drop, the clipboard — are universal. macOS remains Apple's desktop platform, and the Mac's design ethos shaped the iPhone.",
  img="macintosh.jpg",
  refs=[("Wikipedia — Macintosh 128K","https://en.wikipedia.org/wiki/Macintosh_128K"),("Computer History Museum — Macintosh","https://www.computerhistory.org/revolution/personal-computers/17/312")])

E(era="micro", name="The Domain Name System (DNS)", people="Paul Mockapetris, with Jon Postel and the IETF",
  year="1983 (designed); 1985 (deployed)", yearnote="RFC 882/883 in 1983; RFC 1034/1035 in 1987",
  background="As the ARPANET grew, a single hosts.txt file listing every machine became unmanageable. A distributed, hierarchical naming system was needed.",
  purpose="To map human-readable domain names to IP addresses through a distributed hierarchy of name servers.",
  features="A hierarchical namespace (root, TLDs, domains); distributed delegation; caching with TTLs; record types (A, AAAA, MX, CNAME, TXT); UDP-based queries.",
  contribution="The naming layer of the Internet — the reason we type names rather than numbers. It made the web usable and enabled a global namespace for organisations.",
  modern="DNS resolves every web request and underpins email routing, service discovery and cloud infrastructure. DNSSEC and DNS-over-HTTPS address its security and privacy weaknesses.",
  img="dns.jpg",
  refs=[("Wikipedia — Domain Name System","https://en.wikipedia.org/wiki/Domain_Name_System"),("IETF — RFC 1034","https://www.rfc-editor.org/rfc/rfc1034")])

E(era="micro", name="The World Wide Web", people="Tim Berners-Lee, CERN",
  year="1989 (proposal); 1991 (public release)", yearnote="proposal March 1989; first website August 1991; CERN put it in the public domain in 1993",
  background="Berners-Lee, a British software engineer at CERN, was frustrated that documents and data on different computers could not be linked. He proposed a hypertext system to connect them.",
  purpose="To let people share and link documents across the Internet using hypertext.",
  features="HTML for content, HTTP for transfer, URLs for addressing; a browser/editor; a server; hyperlinks connecting documents; later, forms, images and scripting.",
  contribution="Turned the Internet from a research network into a global information and commerce platform. Its open, royalty-free design is why it spread so fast.",
  modern="The Web is the primary interface to digital life — commerce, media, social interaction, education and work. Its standards are maintained by the W3C, which Berners-Lee founded.",
  img="www.jpg",
  refs=[("Wikipedia — World Wide Web","https://en.wikipedia.org/wiki/World_Wide_Web"),("CERN — The Birth of the Web","https://home.cern/science/computing/birth-web")])

E(era="micro", name="Mosaic", people="Marc Andreessen and Eric Bina, NCSA, University of Illinois",
  year="1993", yearnote="first release January 1993; version 1.0 November 1993",
  background="Early browsers were text-only and hard to install. Mosaic was developed at the National Center for Supercomputing Applications with funding from the U.S. government.",
  purpose="To make the Web easy and attractive to use for ordinary people.",
  features="Inline images displayed within the page; a simple point-and-click interface; easy installation; support for forms and bookmarks; versions for Windows, Mac and Unix.",
  contribution="The browser that popularised the Web. Within a year it had millions of users and is widely credited with igniting the 1990s Internet boom.",
  modern="Mosaic's team founded Netscape, whose browser war with Microsoft shaped the modern software industry. Its inline-image model is still how web pages work.",
  img="mosaic.jpg",
  refs=[("Wikipedia — Mosaic (web browser)","https://en.wikipedia.org/wiki/Mosaic_(web_browser)"),("NCSA — Mosaic","https://www.ncsa.illinois.edu/research/project-highlights/ncsa-mosaic/")])

E(era="micro", name="Linux", people="Linus Torvalds and a global community of contributors",
  year="1991", yearnote="first announcement 25 August 1991; version 1.0 in 1994",
  background="Torvalds, a Finnish student, wanted a UNIX-like kernel for his 386 PC that he could study and modify. MINIX was educational but restricted; he released his kernel under the GPL.",
  purpose="To provide a free, open-source, UNIX-compatible operating system kernel.",
  features="Monolithic kernel with loadable modules; POSIX compliance; the GPL licence; distributed development over the Internet; portability across architectures.",
  contribution="The flagship of open-source software and the proof that large-scale collaborative development could produce world-class infrastructure.",
  modern="Linux runs the majority of web servers, all of the top 500 supercomputers, most cloud infrastructure, and — via Android — most of the world's smartphones.",
  img="linux.jpg",
  refs=[("Wikipedia — Linux","https://en.wikipedia.org/wiki/Linux"),("Linux Foundation — History of Linux","https://www.linuxfoundation.org/")])

E(era="micro", name="Java", people="James Gosling and the Green Project team, Sun Microsystems",
  year="1995", yearnote="announced May 1995; JDK 1.0 in January 1996",
  background="Sun's Green Project was building software for consumer electronics and needed a language that could run on many different chips without recompilation.",
  purpose="To provide a portable, object-oriented language with automatic memory management, running on a virtual machine.",
  features="'Write once, run anywhere' via the Java Virtual Machine; bytecode; garbage collection; strong typing; a large standard library; built-in threading; sandboxed applets for the early web.",
  contribution="Popularised the virtual machine model and brought garbage collection and object orientation to mainstream enterprise software.",
  modern="Java remains one of the most used languages in enterprise systems and Android development. The JVM now hosts Kotlin, Scala, Clojure and Groovy, and inspired .NET's CLR.",
  img="java.jpg",
  refs=[("Wikipedia — Java (programming language)","https://en.wikipedia.org/wiki/Java_(programming_language)"),("Oracle — The History of Java Technology","https://www.oracle.com/java/history/")])

E(era="micro", name="Google Search (PageRank)", people="Larry Page and Sergey Brin, Stanford University",
  year="1998", yearnote="Google Inc. founded 4 September 1998; PageRank paper published 1998",
  background="Early search engines ranked pages by keyword frequency and were easily gamed. Page and Brin, PhD students at Stanford, proposed ranking by the link structure of the web itself.",
  purpose="To rank web pages by importance using the number and quality of links pointing to them.",
  features="PageRank — a link-analysis algorithm treating links as votes, weighted by the voter's own importance; a clean interface; advertising separated from results; massive parallel infrastructure.",
  contribution="Made web search genuinely useful and established the dominant business model of the consumer Internet. It turned the web into a navigable, ranked corpus.",
  modern="Search is the primary gateway to online information, and PageRank's link-analysis idea influenced social network analysis, recommendation systems and citation metrics.",
  img="google.jpg",
  refs=[("Wikipedia — PageRank","https://en.wikipedia.org/wiki/PageRank"),("Stanford — The PageRank Citation Ranking","http://ilpubs.stanford.edu:8090/422/")])

E(era="micro", name="Wi-Fi (IEEE 802.11)", people="IEEE 802.11 working group; key contributors from NCR, AT&T, Lucent and others; CSIRO contributed patent-critical work",
  year="1997 (first standard); 1999 (802.11b, mass adoption)", yearnote="802.11 ratified 1997; Wi-Fi Alliance founded 1999",
  background="Wireless LANs were proprietary and incompatible. The IEEE formed a working group in 1990 to standardise a wireless Ethernet-like technology in the 2.4 GHz band.",
  purpose="To provide wireless local-area networking at Ethernet-like speeds.",
  features="Radio transmission in unlicensed bands; CSMA/CA; 802.11b at 11 Mbps in 2.4 GHz; later 802.11a/g/n/ac/ax with MIMO and multi-gigabit rates; WPA/WPA2/WPA3 security.",
  contribution="Untethered local networking, and the technology that made laptops, smartphones and the Internet of Things practical.",
  modern="Wi-Fi carries the majority of mobile data traffic worldwide. Wi-Fi 6/6E and Wi-Fi 7 continue to raise throughput and density.",
  img="wifi.jpg",
  refs=[("Wikipedia — Wi-Fi","https://en.wikipedia.org/wiki/Wi-Fi"),("IEEE — 802.11 Standards","https://www.ieee802.org/11/")])

E(era="micro", name="USB", people="Compaq, DEC, IBM, Intel, Microsoft, NEC and Nortel (the USB Implementers Forum)",
  year="1996 (USB 1.0); 2000 (USB 2.0)", yearnote="USB 1.0 specification January 1996; USB 2.0 April 2000",
  background="The back of a 1990s PC was a chaos of incompatible ports — serial, parallel, PS/2, game ports. Seven companies collaborated to define a single universal bus.",
  purpose="To provide one standard connector for peripherals, with plug-and-play and hot-swapping.",
  features="A host-controlled bus; hot-swap; plug-and-play enumeration; bus power; 1.5/12 Mbps (USB 1.1), 480 Mbps (2.0), 5–20 Gbps (3.x), 80 Gbps (USB4 v2); USB-C reversible connector.",
  contribution="Eliminated port proliferation and made connecting peripherals trivial. It became the universal interface for computing accessories and, via USB-C, for charging and video.",
  modern="USB-C is now the default connector for laptops, phones, tablets and countless devices, and USB Power Delivery has unified charging across the industry.",
  img="usb.jpg",
  refs=[("Wikipedia — USB","https://en.wikipedia.org/wiki/USB"),("USB Implementers Forum","https://www.usb.org/")])

E(era="micro", name="Wikipedia", people="Jimmy Wales and Larry Sanger",
  year="2001", yearnote="launched 15 January 2001",
  background="Nupedia, a peer-reviewed free encyclopedia, was too slow. The wiki model — editable pages with version history — was adopted as a faster complement.",
  purpose="To build a free, openly editable encyclopedia covering all human knowledge.",
  features="Wiki editing; version history and diffs; a neutral-point-of-view policy; volunteer administration; free licensing (CC BY-SA); MediaWiki software; hundreds of language editions.",
  contribution="Demonstrated that mass collaboration could produce a large, high-quality reference work, and became the default starting point for research worldwide.",
  modern="One of the most visited sites on the Internet, and a critical piece of AI training data and public knowledge infrastructure.",
  img="wikipedia.jpg",
  refs=[("Wikipedia — Wikipedia","https://en.wikipedia.org/wiki/Wikipedia"),("Wikimedia Foundation","https://wikimediafoundation.org/")])

E(era="micro", name="The iPhone", people="Apple Inc. — Steve Jobs, Jony Ive and the iPhone engineering team",
  year="2007", yearnote="announced 9 January 2007; released 29 June 2007; App Store 2008",
  background="Mobile phones were dominated by physical keypads and styluses. Apple combined a multi-touch screen, a full web browser and an iPod into a single device, betting that software keyboards and direct manipulation would win.",
  purpose="To put the Internet, communication and media into a pocketable touchscreen device.",
  features="Multi-touch capacitive screen; a full Safari browser; visual voicemail; accelerometer; a software keyboard; later the App Store, GPS, high-resolution cameras and biometrics.",
  contribution="Created the modern smartphone category and the app economy. It moved computing from the desk to the pocket and made mobile the primary way most people access the Internet.",
  modern="The smartphone is the most widely used computer in history. iOS and Android together account for essentially all mobile computing, and the App Store model reshaped software distribution.",
  img="iphone.jpg",
  refs=[("Wikipedia — iPhone (1st generation)","https://en.wikipedia.org/wiki/IPhone_(1st_generation)"),("Apple — iPhone","https://www.apple.com/iphone/")])

E(era="micro", name="Amazon Web Services and Cloud Computing", people="Amazon (Andy Jassy, Werner Vogels and team); earlier foundations in utility computing and virtualization",
  year="2006", yearnote="S3 launched March 2006; EC2 launched August 2006",
  background="Amazon had built large-scale infrastructure for its retail business and realised it could rent out the excess as a utility. Virtualization (VMware, Xen) made multi-tenant compute practical.",
  purpose="To provide on-demand, pay-as-you-go computing, storage and networking over the Internet.",
  features="Elastic compute (EC2), object storage (S3), managed databases, auto-scaling, global regions and availability zones, APIs for everything, per-second billing.",
  contribution="Created the cloud computing industry and changed how software is built and operated. It lowered the capital barrier to launching a technology company to near zero.",
  modern="Cloud platforms (AWS, Azure, Google Cloud) host a large share of the Internet. Cloud-native practices — containers, microservices, serverless — define modern software architecture.",
  img="aws.jpg",
  refs=[("Wikipedia — Amazon Web Services","https://en.wikipedia.org/wiki/Amazon_Web_Services"),("AWS — About AWS","https://aws.amazon.com/about-aws/")])

E(era="micro", name="Bitcoin and Blockchain", people="Satoshi Nakamoto (pseudonymous)",
  year="2008 (whitepaper); 2009 (network launch)", yearnote="whitepaper 31 October 2008; genesis block 3 January 2009",
  background="After the 2008 financial crisis, a pseudonymous author proposed a peer-to-peer electronic cash system that needed no trusted intermediary, solving the double-spend problem without a central authority.",
  purpose="To enable direct value transfer between parties over an open network, secured by cryptography and consensus.",
  features="A public append-only ledger of transactions; proof-of-work consensus; cryptographic hashing and digital signatures; a fixed supply schedule; decentralised validation by nodes.",
  contribution="Introduced blockchain — a tamper-evident distributed ledger — and launched the cryptocurrency and decentralised-finance industries.",
  modern="Blockchain is used for payments, supply-chain tracking, digital identity and smart contracts. Central bank digital currencies and tokenised assets are active areas of development.",
  img="bitcoin.jpg",
  refs=[("Wikipedia — Bitcoin","https://en.wikipedia.org/wiki/Bitcoin"),("Bitcoin — Original Whitepaper","https://bitcoin.org/bitcoin.pdf")])

E(era="micro", name="Git", people="Linus Torvalds",
  year="2005", yearnote="first release April 2005; developed in about two weeks",
  background="The Linux kernel project lost access to its proprietary version-control system, BitKeeper. Torvalds wrote a replacement designed around distributed operation and cryptographic integrity.",
  purpose="To manage source code history in a fast, distributed, non-linear way.",
  features="Distributed repositories; content-addressed storage (SHA-1/SHA-256); cheap branching and merging; atomic commits; a staging area; designed for speed and integrity.",
  contribution="Became the de facto standard for version control and enabled the modern open-source and DevOps workflow.",
  modern="GitHub, GitLab and Bitbucket built platforms on Git, and CI/CD pipelines are triggered by Git events. It is a foundational tool of professional software development.",
  img="git.jpg",
  refs=[("Wikipedia — Git","https://en.wikipedia.org/wiki/Git"),("Git — About","https://git-scm.com/about")])

E(era="micro", name="Docker and Containerisation", people="Solomon Hykes and dotCloud (later Docker, Inc.)",
  year="2013", yearnote="released as open source in March 2013",
  background="Virtual machines were heavy — each carried a full OS. Linux namespaces and cgroups allowed process isolation without that overhead, and Docker packaged the idea into a usable tool with an image registry.",
  purpose="To package an application with its dependencies into a portable, isolated container.",
  features="OS-level virtualisation; immutable images; layered filesystems; a registry for sharing images; a simple CLI and Dockerfile build format; near-instant startup.",
  contribution="Made application deployment reproducible and portable, and became the foundation of cloud-native software delivery.",
  modern="Containers are the standard unit of deployment. Kubernetes orchestrates them at scale, and container images underpin most modern CI/CD and serverless platforms.",
  img="docker.jpg",
  refs=[("Wikipedia — Docker","https://en.wikipedia.org/wiki/Docker_(software)"),("Docker — What is a Container","https://www.docker.com/resources/what-container/")])

E(era="micro", name="Kubernetes", people="Google (Joe Beda, Brendan Burns, Craig McLuckie), now the CNCF",
  year="2014 (announced); 2015 (v1.0)", yearnote="announced June 2014; 1.0 released July 2015; donated to CNCF",
  background="Google had run containers internally for a decade via Borg. As Docker spread, Google open-sourced a container orchestrator based on those lessons.",
  purpose="To automate deployment, scaling and management of containerised applications across clusters.",
  features="Declarative configuration; automatic scheduling and self-healing; horizontal scaling; service discovery and load balancing; rolling updates; a large ecosystem of operators and extensions.",
  contribution="Became the de facto standard for container orchestration and the operating system of the cloud.",
  modern="Kubernetes runs a large share of production workloads in every major cloud, and its API patterns have influenced platform engineering broadly.",
  img="kubernetes.jpg",
  refs=[("Wikipedia — Kubernetes","https://en.wikipedia.org/wiki/Kubernetes"),("Kubernetes — Documentation","https://kubernetes.io/docs/concepts/overview/")])

E(era="micro", name="CUDA and GPU Computing", people="NVIDIA (Ian Buck and team)",
  year="2006 (CUDA announced); 2007 (SDK released)", yearnote="CUDA 1.0 released 2007",
  background="GPUs were built for graphics, but their thousands of parallel cores suited many scientific problems. Early GPGPU work required abusing graphics APIs; CUDA exposed them as a general programming platform.",
  purpose="To let programmers use NVIDIA GPUs as massively parallel processors for general computation.",
  features="A C/C++ extension for writing kernels; a hierarchy of threads, blocks and grids; shared memory; libraries (cuBLAS, cuDNN); a mature toolchain and profiler.",
  contribution="Created the GPU-computing field and, crucially, provided the compute platform on which modern deep learning was built.",
  modern="CUDA is the substrate of the AI boom. Training and inference for large models run overwhelmingly on NVIDIA GPUs, and CUDA's ecosystem is a major competitive moat.",
  img="cuda.jpg",
  refs=[("Wikipedia — CUDA","https://en.wikipedia.org/wiki/CUDA"),("NVIDIA — CUDA Toolkit","https://developer.nvidia.com/cuda-toolkit")])

E(era="micro", name="The Transformer Architecture", people="Ashish Vaswani and colleagues at Google Brain and Google Research",
  year="2017", yearnote="'Attention Is All You Need', June 2017",
  background="Recurrent networks processed text sequentially, which limited parallelism and long-range context. The Transformer replaced recurrence entirely with self-attention.",
  purpose="To model sequences using attention alone, enabling parallel training on large datasets.",
  features="Self-attention and multi-head attention; positional encodings; encoder–decoder stacks; residual connections and layer normalisation; highly parallelisable on GPUs.",
  contribution="The architecture behind modern large language models and much of contemporary AI. It made training on web-scale data practical.",
  modern="GPT, BERT, Claude, Gemini, Llama and virtually all frontier language models are Transformers, as are many vision, audio and protein-folding models.",
  img="transformer.jpg",
  refs=[("Wikipedia — Transformer (deep learning)","https://en.wikipedia.org/wiki/Transformer_(deep_learning_architecture)"),("arXiv — Attention Is All You Need","https://arxiv.org/abs/1706.03762")])

E(era="micro", name="AlexNet and the Deep Learning Revolution", people="Alex Krizhevsky, Ilya Sutskever and Geoffrey Hinton, University of Toronto",
  year="2012", yearnote="won ImageNet 2012 by a large margin; paper published at NIPS 2012",
  background="Neural networks had been unfashionable for years. Hinton's group combined deep convolutional networks, ReLU activations, dropout and — critically — training on two consumer GPUs.",
  purpose="To classify images into 1,000 categories with high accuracy.",
  features="Eight layers; 60 million parameters; ReLU; dropout; data augmentation; trained on two GTX 580 GPUs for about a week; top-5 error of 15.3% versus 26.2% for the runner-up.",
  contribution="The moment deep learning became the dominant paradigm in AI. It demonstrated that scale, GPUs and deep networks together beat hand-engineered features.",
  modern="AlexNet triggered the modern AI industry. Its successors power image recognition, medical imaging, autonomous vehicles and the vision components of multimodal models.",
  img="alexnet.jpg",
  refs=[("Wikipedia — AlexNet","https://en.wikipedia.org/wiki/AlexNet"),("NIPS 2012 — ImageNet Classification with Deep CNNs","https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html")])

E(era="micro", name="ChatGPT and Large Language Models", people="OpenAI (with foundational work by Google, DeepMind and academic labs)",
  year="2022", yearnote="released 30 November 2022; GPT-4 in March 2023",
  background="Scaling Transformer language models and adding instruction tuning plus reinforcement learning from human feedback produced models that could follow natural-language instructions across many tasks.",
  purpose="To provide a conversational interface to a general-purpose language model.",
  features="Instruction following; multi-turn dialogue; code generation; summarisation and translation; a simple chat interface; later multimodal input and tool use.",
  contribution="Brought generative AI to mass adoption faster than any previous computing technology, and reframed the interface to computers as conversational.",
  modern="LLMs are being embedded in search, software development, customer service, education and creative tools. The field is moving toward agents that take actions, not just answer questions.",
  img="chatgpt.jpg",
  refs=[("Wikipedia — ChatGPT","https://en.wikipedia.org/wiki/ChatGPT"),("OpenAI — Introducing ChatGPT","https://openai.com/index/chatgpt/")])

E(era="micro", name="Quantum Computing (Sycamore and the quantum supremacy claim)", people="Google Quantum AI; foundational work by Richard Feynman, David Deutsch and Peter Shor",
  year="2019", yearnote="Sycamore supremacy claim October 2019; earlier D-Wave and IBM quantum machines",
  background="Feynman observed in 1982 that quantum systems are hard to simulate classically, suggesting a computer built from quantum elements could do it. Shor's 1994 algorithm showed quantum machines could factor integers efficiently.",
  purpose="To perform certain computations — factoring, simulation of molecules, optimisation — exponentially faster than classical computers.",
  features="Superconducting transmon qubits; quantum gates and entanglement; dilution refrigerators near absolute zero; error correction codes; Sycamore's 53 qubits completing a sampling task in minutes that would take a classical supercomputer millennia (a claim later contested).",
  contribution="Demonstrated a computational advantage from quantum hardware and accelerated a global research effort in quantum information science.",
  modern="IBM, Google, Microsoft, IonQ and others are scaling qubit counts and error correction. Practical cryptographically relevant quantum computers remain a research goal, and post-quantum cryptography is already being standardised in anticipation.",
  img="sycamore.jpg",
  refs=[("Wikipedia — Sycamore processor","https://en.wikipedia.org/wiki/Sycamore_processor"),("Nature — Quantum supremacy using a programmable superconducting processor","https://www.nature.com/articles/s41586-019-1666-5")])

E(era="micro", name="RISC and the ARM Architecture", people="RISC ideas: John Cocke (IBM 801), David Patterson (Berkeley RISC), John Hennessy (Stanford MIPS); ARM: Sophie Wilson and Steve Furber, Acorn Computers",
  year="1980s (RISC); 1985 (ARM1); 1990 (ARM Ltd)", yearnote="IBM 801 1980; Berkeley RISC 1981; ARM1 1985; ARM Ltd founded 1990",
  background="Complex instruction sets were hard to pipeline. The RISC insight was that simple, fixed-length instructions executed fast beat complex ones — and compilers could do the work instead.",
  purpose="To design processors with simple instructions, many registers and efficient pipelining.",
  features="Load/store architecture; fixed-length instructions; large register files; pipelining; low power consumption (a key ARM advantage); licensing of the design to many manufacturers.",
  contribution="RISC principles dominate modern processor design, and ARM's low-power, licensable model made it the most widely deployed instruction set in history.",
  modern="ARM cores power nearly all smartphones and tablets, most embedded systems, and now laptops and servers (Apple Silicon, AWS Graviton). RISC-V extends the open-instruction-set idea.",
  img="arm.jpg",
  refs=[("Wikipedia — ARM architecture family","https://en.wikipedia.org/wiki/ARM_architecture_family"),("Wikipedia — Reduced instruction set computer","https://en.wikipedia.org/wiki/Reduced_instruction_set_computer")])

E(era="micro", name="Flash Memory", people="Fujio Masuoka, Toshiba (with Intel commercialising NOR flash)",
  year="1984 (invented); 1988 (NOR flash); 1989 (NAND flash)", yearnote="Masuoka presented the concept in 1984; NAND announced 1989",
  background="EPROM and EEPROM were slow and expensive. Masuoka proposed a memory cell that could be erased electrically in blocks, storing charge on a floating gate.",
  purpose="To provide non-volatile, rewritable semiconductor storage.",
  features="Floating-gate transistors; block erase; NOR for code storage, NAND for dense data storage; no moving parts; shock resistance; steadily falling cost per bit.",
  contribution="Enabled portable electronics — USB drives, memory cards, MP3 players, smartphones and SSDs — and eventually displaced hard disks in most consumer devices.",
  modern="NAND flash is the storage medium of the mobile and cloud era, and 3D NAND stacking has pushed capacities into the hundreds of terabytes per drive.",
  img="flash.jpg",
  refs=[("Wikipedia — Flash memory","https://en.wikipedia.org/wiki/Flash_memory"),("Wikipedia — Fujio Masuoka","https://en.wikipedia.org/wiki/Fujio_Masuoka")])

E(era="micro", name="GPS", people="U.S. Department of Defense (Roger Easton, Ivan Getting, Bradford Parkinson); based on satellite navigation research",
  year="1978 (first satellite); 1995 (full operational capability); 2000 (civilian accuracy)",
  yearnote="first Block I satellite launched 1978; full 24-satellite constellation declared operational 1995; selective availability switched off May 2000",
  background="The U.S. military needed precise positioning and timing. Transit, an earlier Navy system, proved the concept; GPS was designed as a global, all-weather, 24-satellite constellation.",
  purpose="To provide precise position, navigation and timing anywhere on Earth.",
  features="A constellation of satellites broadcasting time signals; trilateration from four or more satellites; atomic clocks; two service levels (military and civilian); selective availability removed in 2000.",
  contribution="A ubiquitous positioning and timing utility. Its precise time signal is used far beyond navigation — in financial networks, power grids and telecommunications.",
  modern="GPS underpins maps, ride-hailing, logistics, agriculture, aviation and smartphone location. It is complemented by Galileo, GLONASS and BeiDou.",
  img="gps.jpg",
  refs=[("Wikipedia — Global Positioning System","https://en.wikipedia.org/wiki/Global_Positioning_System"),("GPS.gov","https://www.gps.gov/")])

E(era="micro", name="Bluetooth", people="Ericsson (Jaap Haartsen and Sven Mattisson), with IBM, Intel, Nokia and Toshiba",
  year="1994 (developed); 1998 (Bluetooth SIG); 1999 (1.0 spec)", yearnote="Ericsson began work 1994; SIG formed 1998; 1.0 released 1999",
  background="Ericsson wanted a short-range radio link to replace cables between phones and accessories. The name comes from the 10th-century Danish king Harald Bluetooth, who united warring tribes.",
  purpose="To provide short-range, low-power wireless communication between personal devices.",
  features="2.4 GHz ISM band; frequency hopping; piconets of up to eight devices; low power consumption; profiles for headsets, keyboards, audio and file transfer; later BLE for IoT.",
  contribution="Eliminated cables for personal devices and created the wireless accessory market.",
  modern="Bluetooth is in billions of devices — earbuds, watches, cars, keyboards, medical sensors — and Bluetooth Low Energy is a key protocol for the Internet of Things.",
  img="bluetooth.jpg",
  refs=[("Wikipedia — Bluetooth","https://en.wikipedia.org/wiki/Bluetooth"),("Bluetooth SIG","https://www.bluetooth.com/")])

E(era="micro", name="The Raspberry Pi", people="Raspberry Pi Foundation — Eben Upton, Rob Mullins, Jack Lang and Alan Mycroft",
  year="2012", yearnote="first units shipped 29 February 2012",
  background="Upton, at Cambridge, noticed that applicants to computer science had little hands-on programming experience. He wanted an affordable, programmable computer for education.",
  purpose="To provide a low-cost, credit-card-sized computer for teaching and hobbyist projects.",
  features="A single-board computer with GPIO pins; ARM SoC; Linux-based OS; prices from $5 to $75; HDMI, USB and networking; enormous community documentation.",
  contribution="Lowered the cost of entry to physical computing and revived hands-on computer education worldwide.",
  modern="Raspberry Pi boards run home automation, media centres, industrial controllers, scientific instruments and school curricula. Over 60 million units have been sold.",
  img="raspberry-pi.jpg",
  refs=[("Wikipedia — Raspberry Pi","https://en.wikipedia.org/wiki/Raspberry_Pi"),("Raspberry Pi Foundation","https://www.raspberrypi.org/")])

E(era="micro", name="Python", people="Guido van Rossum",
  year="1991", yearnote="first release February 1991; Python 3 in 2008",
  background="Van Rossum, at CWI in the Netherlands, wanted a language that was easy to read and quick to write, drawing on ABC and Modula-3. He named it after Monty Python.",
  purpose="To provide a clear, readable, general-purpose language with batteries included.",
  features="Significant indentation; dynamic typing; automatic memory management; a large standard library; extensive third-party ecosystem (NumPy, pandas, Django, PyTorch); excellent for scripting and data work.",
  contribution="Became the dominant language for data science, machine learning, automation and education, and one of the most used languages overall.",
  modern="Python is the primary language of AI research and data analysis, and is widely used in web backends, DevOps and scientific computing.",
  img="python.jpg",
  refs=[("Wikipedia — Python (programming language)","https://en.wikipedia.org/wiki/Python_(programming_language)"),("Python Software Foundation","https://www.python.org/")])

E(era="micro", name="Deep Blue", people="IBM — Feng-hsiung Hsu, Murray Campbell and team",
  year="1997", yearnote="defeated Garry Kasparov in a six-game match, May 1997",
  background="Chess had long been a benchmark for machine intelligence. IBM's Deep Blue combined custom chess chips with massive parallel search and human-tuned evaluation.",
  purpose="To play chess at world-champion level.",
  features="480 custom VLSI chess processors plus 30 RS/6000 nodes; about 200 million positions per second; a large opening book and endgame database; alpha-beta search with extensions.",
  contribution="The first time a computer defeated a reigning world chess champion in a match under standard time controls — a landmark in AI and a global cultural moment.",
  modern="Deep Blue's brute-force-plus-evaluation approach was later overtaken by AlphaZero's self-learning methods, but it demonstrated that machines could surpass humans in domains thought to require intuition.",
  img="deep-blue.jpg",
  refs=[("Wikipedia — Deep Blue (chess computer)","https://en.wikipedia.org/wiki/Deep_Blue_(chess_computer)"),("IBM — Deep Blue","https://www.ibm.com/history/deep-blue")])
