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

The catalog is the source of truth for published courses. Arduino, ESP32,
FreeRTOS, and IoT material is organized as one embedded-systems curriculum;
the separate top-level course directories are legacy content and are not
published as independent courses. Keep them intact until each file has been
reviewed against the cataloged embedded lesson before migrating or removing it.
For every published lesson, keep the locale course index and root `index.xml`
entry synchronized, including the lesson ID, file path, and test ID. The pack
validator checks this cross-reference so published lessons remain addressable.

C and C++ are separate programming-language courses. Their AZ/TR/EN/RU
curricula now include the compilation/linking pipeline, object files and
static archives, Make targets and prerequisites, and target-based CMake
projects. The C path also demonstrates header guards, translation units, a runnable
multi-file program, the introductory `const`/`restrict` access contract, and
opaque-pointer API design, plus checked numeric input parsing with `strtol`
and `errno`, and examples distinguishing the C behavior categories.
The C course also includes a small `assert`-based test harness that guards
against accidental `NDEBUG` builds and a `volatile` note that distinguishes
device access from thread synchronization.
Each course has build examples and localized diagnostic quizzes. The broader
curricula and remaining audit work are still being added in staged, verified
modules. C++ now also demonstrates Rule of Five ownership transfer for a
`FILE*` wrapper while recommending Rule of Zero through standard RAII members.
