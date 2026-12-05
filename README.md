# course_pack

Multilingual programming, embedded-systems, and IT-support lessons.
The networking curriculum now includes 15 modules in Azerbaijani, Turkish,
English, and Russian, with localized diagrams and quizzes. It includes
step-by-step Windows, Linux, and macOS installation guidance, computer
components, operating-system history, and VirtualBox/VMware virtualization.

Versioned release notes are available in `changelog.json`. The `releaseNotes`
field in `meta.json` points to this JSON file; entries include an ISO-formatted
release date and localized titles, summaries, and change lists for display
during course updates and on the app's About screen.

Before publishing a pack update, run
`python3 tools/generate_delta_manifest.py` from this repository. It validates
the pack version and channel, then writes a SHA-256 and size manifest for every
tracked or non-ignored content file. The app uses that manifest to transfer
only changed files; do not edit the generated `delta-manifest.json` by hand.
The first install and branches without this manifest continue to use the full
GitHub archive.

The catalog is the source of truth for published courses. Arduino, ESP32,
FreeRTOS, and IoT material is organized as one embedded-systems curriculum;
the separate top-level course directories are legacy content and are not
published as independent courses. Keep them intact until each file has been
reviewed against the cataloged embedded lesson before migrating or removing it.
For every published lesson, keep the locale course index and root `index.xml`
entry synchronized, including the lesson ID, file path, and test ID. The pack
validator checks this cross-reference so published lessons remain addressable.

C and C++ are separate programming-language courses. Both introduce core
syntax, input, control flow, functions, and data structures before advanced
material; C++ also introduces classes in its beginner sequence. Make, CMake,
compiler flags, optimization, and
Windows/macOS/Linux toolchain setup are at the end of each course. C and C++
also retain localized lessons and quizzes for linking, memory, and language-
specific advanced topics.
The first C and C++ lessons introduce each language's history, original goals,
impact, and current standards in Azerbaijani, Turkish, English, and Russian.

C, C++, Python, and SQL use GeeksforGeeks tutorial sections as a curriculum
reference, while all lesson explanations, examples, and assessments are
original. Their published paths cover basics, functions, data structures,
object-oriented programming, file handling, databases, and advanced topics.
Each major section ends with one project, one combined unit quiz, and exercises;
each course ends with a course-wide final quiz.
The C and C++ paths also put Make, CMake, compiler flags, optimization, and
Windows/macOS/Linux toolchain setup at the end.
The C++ advanced section includes CUDA kernels, thread blocks, device memory,
performance, and synchronization, using GeeksforGeeks and NVIDIA documentation.

GeeksforGeeks does not provide a complete Rust tutorial sequence comparable
to its C, C++, Python, and SQL tutorials. Rust therefore follows the official
Rust Book, with its introduction additionally referencing the GFG Rust guide;
embedded and networking lessons follow their vendor and standards references.
Keep advanced topics beyond each tutorial's core sequence grouped at the end.
These courses keep localized AZ/TR/EN/RU indexes and quizzes in sync with the
root catalog.
