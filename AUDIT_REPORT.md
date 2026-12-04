# Course-pack audit baseline

Date: 2026-12-03

## Scope and method

Read `AGENTS.md`, `README.md`, `meta.json`, `index.xml`, `changelog.json`, and
`catalog.json` before making changes. Recounted topic/test files and XML
references, inspected representative topic/test schemas, and added
`tools/validate_pack.py` plus `ORPHANS.csv`. No course content was deleted or
rewritten during this baseline pass.

## Reproduced counts

| Measure | Observed |
| --- | ---: |
| `index.xml` topic entries | 984 |
| Distinct topic IDs in `index.xml` | 324 |
| IDs used by more than one XML topic | 220 |
| Extra occurrences among repeated IDs | 660 |
| Topic JSON files | 1,796 |
| Topic files not referenced by `index.xml` | 812 |
| Test JSON files | 1,320 |
| Questions in test JSON files | 9,404 |
| Baseline questions whose explanation exactly equals the answer | 3,560 |
| Baseline topic files smaller than 1,536 bytes | 97 |
| Topics with `requires_visual: true` | 1,318 |
| Cataloged courses | 5 |
| Catalog `courseIndexes` locale paths | 20 |

The scan found 4,000 code spans and these span types: `text`, `code`, `detail`,
`tip`, `warning`, `diagram`, and `image`. The 97 small-file count uses an exact
1,536-byte cutoff; it differs from the supplied 92-file estimate and should be
treated as an inventory signal, not a content verdict. `ORPHANS.csv` lists all
812 unreferenced topic files, their sizes, a heuristic nearest indexed
candidate, and a review recommendation. No automatic deletion was performed.
`PLACEHOLDER_REVIEW.csv` currently lists 557 topic candidates: 84 are under
1,536 bytes and 524 contain visible snake-case candidates (some meet both
criteria). These are review signals rather than automated decisions.

The catalog lists the embedded curriculum, not independent Arduino, ESP32,
FreeRTOS, or IoT courses. The README records the chosen architecture: publish
these topics as one embedded-systems curriculum and retain the separate
directories as legacy material until each file is individually adjudicated.

## Completed corrections in this pass

- Migrated all 984 XML-indexed topic IDs and their quiz IDs to locale-specific
  unique identifiers, updating topic JSON, test JSON, question `topicId`
  references, course `index.json` entries, and `index.xml` references together.
  880 topic IDs and 168 quiz IDs changed; all 984 old/new mappings are recorded
  in `id_migration.json`. A direct consistency check found zero broken identity
  or quiz-file references among the indexed topics.
- Rewrote the C++ memory-management quiz in AZ/TR/EN/RU to six topic-specific
  questions per locale, with matching answer positions and explanations that
  differ from the answer.
- Syntax-checked the existing C++ memory-management lesson example with GCC
  using C++11 and warnings-as-errors; no runtime output is claimed for it.
- Added cataloged C and C++ course entries, four-language indexes/dictionaries,
  and first-program, C array/pointer, and C++ RAII/class lessons with localized
  quizzes and diagrams.
- Compiled and ran both examples in all eight localized lessons; actual output
  matched each lesson's expected output.
- Compiled and ran all 16 examples in the C array and C++ RAII lessons across
  four locales; actual output matched each expected result.
- Compiled and ran all 16 examples in the C pointer and C++ class lessons
  across four locales; actual output matched each expected result.
- Compiled and ran all 16 examples in the C and C++ type lessons across four
  locales; actual output matched each expected result.
- Compiled and ran all 16 examples in the C and C++ function lessons across
  four locales; actual output matched each expected result.
- Added C/C++ standard, compiler, array, pointer, type, function, RAII, and
  class references to `meta.json`, along with eleven four-language glossary
  entries before the memory lesson batch.
- Added four-language lessons on checked C allocation/reallocation and C++
  unique ownership/move transfer, each with a diagram and six localized quiz
  questions.
- Compiled and ran all 16 code listings in the new C/C++ memory lessons with
  warnings-as-errors; outputs matched the lesson text.
- Added C/C++ memory references to `meta.json` and a four-language glossary
  term for unique ownership.
- Added four-language lessons on C structures and C++ function templates, with
  six quiz questions and diagrams per locale.
- Compiled and ran all 16 examples in the new C/C++ lessons with
  warnings-as-errors; outputs matched the lesson text.
- Added C structure and C++ function-template references to `meta.json` and
  corresponding four-language glossary terms.
- Added four-language lessons on C enums/unions and C++ containers, with
  matching quiz sets and diagrams; compiled and ran all 16 examples with
  warnings-as-errors and checked expected output.
- Added C enum/union and C++ container references to `meta.json`, glossary
  entries, and the localized 1.1.25 changelog entry.
- Added four-language lessons on C preprocessing/macros and C++ standard
  algorithms, with matching quiz sets and diagrams; compiled and ran all 16
  examples with warnings-as-errors and checked expected output.
- Added C preprocessor and C++ algorithm references to `meta.json` and the
  glossary, and recorded these modules in the localized 1.1.26 changelog entry.
- Added four-language lessons on bounded C input/output and C++ exception
  handling and stack unwinding, with six quiz questions and diagrams per
  locale. All 16 examples compile with warnings-as-errors and match expected
  output.
- Registered the lessons in all course indexes and `index.xml`, added source
  references and glossary terminology, and created localized release 1.1.27.
- Added four-language lessons on C strings and C++ inheritance/polymorphism,
  with six quiz questions and diagrams per locale. Compiled and ran all 16
  examples with warnings-as-errors and matched the stated output.
- Added four-language lessons on C selection/loops and C++ lambda captures.
  Compiled and ran all 16 examples, and redistributed correct-answer positions
  consistently across locales for six recent quiz sets.
- Added corresponding source and glossary references; localized release
  entries through 1.1.29 are present.
- Added four-language lessons on C bit masks and C++ `std::string` /
  `std::string_view`, with localized quizzes and diagrams. Compiled and ran
  all 16 examples with warnings-as-errors and matched expected output.
- Added the corresponding sources and glossary terminology in localized
  release 1.1.30.
- Added four-language lessons on checked C integer arithmetic and C++
  value categories/move semantics. All 16 examples compile with
  warnings-as-errors and match expected output.
- Added corresponding primary references and glossary entries in localized
  release 1.1.31.
- The latest package count is 1,248 `index.xml` topic entries, 1,980 topic
  files, 1,504 test files, and 10,388 questions across on-disk test files.
- All four release-version fields match at 1.1.35. The complete validator
  reports 4,412 remaining legacy findings after the latest catalog-index fix
  and quiz repairs;
  the new C/C++ toolchain modules have no validator findings.
  `git diff --check` passes.
- Reconciled all 80 lesson entries present in published Python, Embedded, and
  Networking course indexes but missing from `index.xml`. Migrated their topic
  IDs to locale-specific IDs, updated question `topicId` references and the
  migration map, preserved existing test IDs, and added the records to the
  correct localized XML groups. The validator now reports zero catalog-index /
  XML mismatches; all 28 locale-parity rows pass. Removed only these 80 rows
  from `ORPHANS.csv`; all lesson files remain intact, with 732 orphan candidates
  still requiring manual adjudication.
- Compiled and ran all 224 C and C++ lesson code examples across AZ/TR/EN/RU
  with warnings-as-errors; every captured output matched its lesson.
- Extended `tools/validate_pack.py` to compile every C/C++ course code span
  with GCC/G++ in C17/C++20 modes using warnings-as-errors. The integrated
  compile check passes for all 224 examples.
- Checked all 148 URLs in `meta.json`: 141 returned successful HEAD responses,
  six servers denied automated access with HTTP 403, and one Rust Book URL
  returned 404. Confirmed the replacement Rust Book concurrency URL directly,
  updated it in all four localized lessons and `meta.json`, and released the
  correction as 1.1.32. The six HTTP 403 sources remain unverified.
- Aligned answer-option positions across all four locales for 317 topic groups
  by preserving the Azerbaijani correct-answer position sequence and
  reordering distractors as needed; 941 localized test files changed. The
  validator count fell by 317, and an independent parity check now finds no
  correct-answer-position mismatches.
- Added three toolchain lessons to each C and C++ course in AZ/TR/EN/RU:
  object files/linking, Make, and CMake. The lessons include linker-error
  diagnostics, Make prerequisites/automatic variables, target-based CMake,
  platform tool references, and localized quizzes. All 24 runnable build
  demos (six topics across four locales) were executed with GCC/G++, GNU Make,
  and CMake; each printed the expected `42`.
- Added a C opaque-pointer API lesson and quiz in AZ/TR/EN/RU. The implementation
  hides the structure definition in its source file, documents allocation and
  caller ownership, and builds as separate C17 translation units with
  warnings-as-errors; all four labs print `1`. Quiz explanations are distinct,
  with aligned answer positions `[2, 3, 1, 3]`.
- Added a C input-error lesson in AZ/TR/EN/RU. It uses `strtol`, clears and
  checks `errno`/`ERANGE`, validates the end pointer and trailing text, and
  leaves the output parameter unchanged on failure. The example compiles as
  C17 with warnings-as-errors; the WG14 draft and C library references were
  checked. Four localized quizzes use distinct explanations and aligned answer
  positions `[2, 0, 3, 1]`.
- Added a C behavior-categories lesson in AZ/TR/EN/RU, distinguishing
  undefined, implementation-defined, and unspecified behavior with signed
  overflow, plain `char` signedness, and function-argument evaluation order.
  The runnable C17 example uses side-effect-free arguments; the four-question
  quizzes have distinct explanations and aligned answer positions
  `[0, 2, 1, 3]`. The WG14 draft and C behavior/evaluation references were
  checked.
- Added a minimal C `assert` test harness in AZ/TR/EN/RU. It fails compilation
  if `NDEBUG` is defined, keeps test expressions free of side effects, and
  distinguishes assertions from external-input validation. All four C17
  examples pass with warnings-as-errors and print `2 checks passed`; quizzes
  use aligned answer positions `[1, 3, 0, 2]`.
- Added a C `volatile` note in AZ/TR/EN/RU. It separates implementation-defined
  volatile access from atomicity, inter-thread synchronization, and
  target-specific device-register access. The localized quizzes use aligned
  positions `[2, 0, 3, 1]`; examples compile as C17 with warnings-as-errors.
- Added a C++ Rule of Five/Zero lesson in AZ/TR/EN/RU. The `FILE*` owner
  disables copying, transfers ownership in both move construction and
  assignment, and closes replaced resources. Four localized quizzes use
  distinct explanations and aligned positions `[3, 0, 2, 1]`; all four
  examples compile and run with C++20 and warnings-as-errors.
- Added a C++ testing and bounds-safety lab in AZ/TR/EN/RU. It tests valid and
  out-of-range `std::vector::at` access, catches `std::out_of_range`, and
  reports a failing test through a nonzero process exit status. The C++11
  example compiles with warnings-as-errors and passes all three checks; quiz
  positions align at `[1, 2, 0, 3]`.

## Locale parity and quiz batch

- Added `tools/locale_parity.py` and generated `LOCALE_PARITY.csv` for all
  seven catalog courses and four locales. All 28 locale rows have matching
  topic and test stems, question IDs/order, and correct-answer positions:

  | Course | Topics/tests per locale | Questions per locale |
  | --- | ---: | ---: |
  | C | 25 | 129 |
  | C++ | 21 | 115 |
  | Embedded | 136 | 549 |
  | Networking | 15 | 78 |
  | Python | 67 | 273 |
  | Rust | 25 | 100 |
  | SQL | 23 | 92 |

- The parity scan distinguishes indexed course quizzes from test files on
  disk. Each locale has one additional unindexed test bank for embedded
  (528 questions), Python (66), Rust (100), SQL (92), and networking (35).
  These files were retained and are reported by name in `LOCALE_PARITY.csv`;
  they were not silently treated as indexed lessons.
- This automated parity check verifies identifier stems, test/question
  structure, question order, and correct-answer positions; it does not prove
  that translated prompts, explanations, or lesson depth are semantically
  equivalent. Manual localization and depth review remain open.
- Reworked a batch of embedded-course quizzes: circuit basics, resistors,
  capacitor polarity, circuit
  symbols, binary/hexadecimal, C++ headers/extern, macros/constants,
  fixed-width types, const/constexpr pointers, the Arduino buzzer, and
  enum/union/bit operations, UART/I2C/SPI, CAN/TWAI, Wi-Fi local portal, and
  Zigbee mesh, unit/integration testing, 1-Wire/DS18B20, AIoT safe
  decisions/model workflow, Arduino ADC readings, Arduino button input, Arduino
  LED blinking, digital I/O, pull-up/debounce, nonblocking `millis()` timing,
  breadboard wiring, DHT11/DHT22 temperature and relative humidity, the
  16×2 LCD parallel/I2C interface lesson, potentiometer analog input, and relay
  module control/safety, PWM output, RGB LED color mixing, and servo control.
  Across AZ/TR/EN/RU, the
  assessments use aligned question structures and answer positions with
  topic-specific explanations. The CAN/TWAI assessment's answer text was
  aligned with its Azerbaijani option, and the Wi-Fi quiz now tests the
  unencrypted HTTP risk rather than unverified portal-window behavior. The
  Zigbee quiz now uses protocol-specific distractors and explanations. The
  unit-testing quiz now has matching question meanings across locales, and its
  duplicate exam-bank questions were synchronized. Its Wokwi CI source was
  replaced with the verified current documentation URL. Indexed embedded
  answer-identical explanations fell from 360 to 108 per locale; the full
  on-disk embedded count is now 268 per locale, including the unindexed exam
  bank. Across all on-disk test files, 1,472 answer-identical
  explanations remain. The fixed-width lesson's unsupported claim about
  `uint64_t` performance on small boards was removed in all four locales. The
  const-pointer lesson now distinguishes a const-qualified access path from an
  immutable underlying object. The legacy Arduino buzzer lesson was expanded
  in all four locales; its four cloned quiz items and the matching four items
  in the unindexed embedded exam bank were rewritten from the Arduino
  `tone()`/`noTone()` reference. This removed 32 answer-identical explanations.
  The capacitor lesson was expanded in all four locales with objectives,
  explanation, worked example, common mistakes, and summary, citing BIPM unit
  information and Murata component operating guidance. Its assessment tests
  charge and energy storage, part-specific polarity identification, polarized
  connections, and capacitor rating checks. Answer positions align at
  `[0, 0, 2, 2]`, explanations are distinct from their answers, and matching
  questions in the unindexed exam banks were synchronized. Broader
  hardware-specific verification remains open.
  The formula-practice assessment now aligns unit conversions, Ohm's law,
  equal-resistor voltage division, and power/rating checks across AZ/TR/EN/RU.
  Its answer positions are `[1, 2, 3, 0]`; duplicate exam-bank items were
  synchronized and no explanation repeats its answer.
  The integer-types assessment now covers the `byte` range, exact-width types,
  target-dependent `int` width, and appropriate integer-type selection.
  Answer positions remain aligned at `[0, 2, 2, 2]`; duplicate exam-bank items
  were synchronized and explanations now provide reasoning.
  The `extern`/`static` assessment now tests declaration versus definition,
  function-local and file-scope storage/linkage, and `#pragma once` behavior.
  Answer positions are `[0, 3, 1, 1]`; duplicate exam-bank items were
  synchronized and explanations now explain the reasoning.
  The `struct`/`enum` assessment now tests grouping related sensor fields,
  scoped named states, the `Reading` fields, and why raw struct memory is not
  a portable wire format. Its answer positions are `[0, 3, 2, 1]`; duplicate
  exam-bank items were synchronized.
  The string-storage assessment now distinguishes Arduino `String`, fixed
  `char[]` buffers, `char*` pointers, and immutable string literals. Its answer
  positions are `[3, 1, 2, 2]`; duplicate exam-bank items were synchronized.
  The pointer/reference assessment now checks address and dereference
  operators, read-only reference passing, and pointer-null/lifetime safety.
  Answer positions are `[0, 1, 0, 0]`; duplicate exam-bank items were
  synchronized.
  The `volatile`/interrupt assessment now distinguishes visibility from
  atomicity and tests concise-handler and flag-in-main-loop practice. Answer
  positions are `[3, 1, 3, 1]`; duplicate exam-bank items were synchronized.
  The diode assessment now tests one-way conduction, LED lead conventions,
  diode band markings, and model-specific ratings. Its four-locale answer
  positions are `[2, 0, 2, 1]`, explanations are distinct, and the matching
  exam-bank items were synchronized.
  The transistor assessment now covers switching role, BJT/MOSFET control,
  GPIO load limits, and inductive-load protection. Its answer positions align
  at `[3, 0, 2, 1]`; explanations are distinct and exam-bank copies match.
  The component-guide assessment now aligns questions about component roles,
  thermistors/inductors, schematic symbols, and datasheet/fuse safety. Its
  answer positions are `[3, 2, 1, 0]`; explanations are distinct and exam-bank
  copies match.
  The buzzer examples passed host-stub C++ syntax checks; no physical hardware
  was tested. The enum/union example also compiles and runs as a standalone
  C++17 program. The UART/I2C/SPI lesson now points to the official Arduino
  Serial, Wire, and SPI references and has a protocol-specific visual
  description. The Wi-Fi portal lesson now cites the verified Espressif Wi-Fi
  API and official DNSServer captive-portal example; the broken WebServer
  documentation URL was removed. The Wi-Fi code was not tested on physical
  hardware. The current Espressif Zigbee SDK introduction lists Zigbee 4.0,
  while the lesson is titled Zigbee 3.0 and links an unpinned current example;
  that version-scope review remains open. No topic IDs were added in this
  batch. The AIoT quizzes and their exam-bank duplicates now assess sensor
  validation, safe defaults, test-data-based confidence thresholds, training/
  test leakage, evaluation metrics, and matching inference inputs; the lessons
  link to the current official LiteRT overview and conversion documentation.
  The ADC lesson and quiz now distinguish raw readings from calibrated units,
  include board-specific API references, and avoid unsupported fixed resolution
  numbers. The button-input lesson was expanded in AZ/TR/EN/RU with explicit
  INPUT_PULLUP wiring, released-HIGH/pressed-LOW behavior, a consistent
  LED_BUILTIN example, common mistakes, and a summary. Its four quizzes and
  duplicate exam-bank questions now test the same concepts with answer
  positions `[2, 0, 3, 1]` and non-cloned explanations. The Arduino
  InputPullupSerial and Debounce examples were checked as primary references;
  no physical board was tested. The LED lesson now uses LED_BUILTIN consistently
  across locales and describes external LED current limiting without prescribing
  a board-independent resistor value. It no longer attaches the embedded lesson
  to the old D9/330-ohm infographic; the code compiled and its output levels
  passed a host-stub check. No physical board was tested.
- Expanded and localized the digital-I/O and pull-up/debounce lessons in all
  four locales. Reworked both indexed quizzes and synchronized their duplicate
  exam-bank items with aligned answer positions and non-cloned explanations.
  The pull-up/debounce example uses a time-based `millis()` filter with an
  illustrative 50 ms interval, checked against Arduino's official Debounce
  example. The debounce sketch compiled with warnings-as-errors and passed a
  host-stub behavior check for brief and stable input changes; no physical
  board was tested. The embedded index titles now match all four button lesson
  titles.
- Reworked the four-locale `millis()` timing quiz to assess nonblocking interval
  checks, unsigned timer rollover, and the lack of a hard real-time guarantee.
  Correct-answer positions match as `[1, 2, 1, 2]`, explanations differ from
  the answers, and matching copies in the embedded exam banks were updated.
- Expanded the embedded DHT11/DHT22 lesson in AZ/TR/EN/RU with a worked
  Adafruit-library example, dependency/setup notes, failed-read handling, and
  explicit checks for model-specific pinout and electrical documentation.
  Removed unsupported universal wiring, resistor, accuracy, and timing claims.
  Rewrote all four quiz items per locale with aligned answer positions
  `[2, 0, 0, 2]` and synchronized matching exam-bank copies, removing 32
  answer-identical explanations. The code API and dependency were checked
  against the Adafruit library repository and test sketch; no physical sensor
  was tested, and exact hardware specifications remain deferred to the
  manufacturer's documentation for the selected part.
- Expanded the 16×2 LCD lesson in AZ/TR/EN/RU to compare parallel wiring with
  I2C backpacks, explain cursor coordinates and display dimensions, and provide
  a worked LiquidCrystal parallel example. The example's pin mapping was checked
  against Arduino's official HelloWorld sketch; all four quizzes now share
  answer positions `[2, 0, 1, 2]`, use distinct explanations, and have
  synchronized exam-bank copies. I2C backpack addresses and exact module/board
  electrical compatibility remain model-specific; no physical display was
  tested.
- Expanded the photoresistor lesson in AZ/TR/EN/RU with a model-neutral
  voltage-divider explanation and an UNO R3 raw analog-read example. It avoids
  universal resistor values and uncalibrated lux claims; the four assessments
  use aligned answer positions `[0, 0, 2, 2]`, distinct explanations, and
  synchronized exam-bank copies. Arduino's analogRead reference and UNO R3
  documentation were checked; no physical sensor was tested.
- Expanded the potentiometer lesson in AZ/TR/EN/RU with an adjustable
  voltage-divider explanation, safe connection notes, and an UNO R3
  `analogRead(A0)` example that reports raw readings without implying
  universal calibration. The four quizzes use aligned answer positions
  `[1, 0, 2, 1]`, distinct explanations, and synchronized exam-bank copies.
  The example requires validation against the exact potentiometer and board;
  no physical hardware was tested.
- Expanded the relay lesson in AZ/TR/EN/RU around digital-output logic,
  model-specific module behavior, and safety boundaries. The worked example
  controls only `LED_BUILTIN`; no relay or load is connected, and the lesson
  gives no mains-wiring steps. The four quiz sets use answer positions
  `[0, 2, 1, 3]` and synchronized exam-bank copies. Arduino's official
  `pinMode`, `digitalWrite`, `delay`, and Blink references were checked; no
  relay module or physical load was tested.
- Expanded the PWM lesson in AZ/TR/EN/RU to distinguish PWM from a DAC output
  and show a gradual UNO R3 D9 duty-cycle example. The aligned quizzes use
  answer positions `[1, 2, 3, 2]`, with synchronized exam-bank copies. Arduino's
  `analogWrite` reference and UNO R3 hardware/pinout documentation were checked;
  other board mappings remain board-specific.
- Expanded the RGB LED lesson in AZ/TR/EN/RU with separate channel control,
  common-anode inversion, and a resistor per color channel. The quizzes use
  answer positions `[1, 0, 0, 2]` and synchronized bank copies. The example uses
  documented UNO R3 PWM pins; exact LED pin order, common terminal, and ratings
  remain deferred to the selected part's manufacturer documentation.
- Expanded the servo lesson in AZ/TR/EN/RU using Arduino's official Servo
  library API and moderate position commands, while clarifying that commands
  are not calibrated mechanical angles. The assessments use aligned answer
  positions `[2, 1, 3, 2]` and synchronized exam-bank copies. The library API
  was checked against Arduino documentation and its official repository; exact
  SG90 model ratings and hardware behavior remain unverified.
- Replaced the Arduino starter-kit quiz's copied explanations and unrelated
  distractors with questions about LDR sensing, breadboard prototyping, LED
  current limiting, and checking model-specific module documentation. Matching
  exam-bank copies now use answer positions `[0, 2, 1, 2]`; no fixed
  electrical limits are claimed.
- Expanded the breadboard lesson in all four locales to qualify model-specific
  contact/rail layouts, add a worked UNO R3 LED series-circuit example, note
  power-off inspection and component/board limits, and provide localized visual
  descriptions. Updated sources to Arduino's UNO R3 hardware page and Blink
  example. The shared sketch compiled and ran with host stubs; no board was
  physically tested.
- Rewrote all 50 cloned explanations in each locale of the unindexed Python
  exam bank. The four banks now contain no answer-identical explanations.
  Answer positions in matching unindexed Python, Rust, Embedded, SQL, Arduino,
  ESP32, FreeRTOS, and IoT exam banks were aligned to AZ while preserving each
  localized correct answer. The locale-parity tool now includes normalized
  unindexed-bank signatures; all catalog-course question-ID and answer-position
  checks pass.
- Expanded the English, Turkish, and Russian circuit-basics lesson to match
  the Azerbaijani lesson's coverage of power calculations, component ratings,
  board-kit context, and low-voltage wiring safety. All four locales now use
  the same 10-minute estimate and cite the same Arduino power-pins reference.
- Repaired the four-question Wi-Fi UDP/NTPClient assessment in AZ/TR/EN/RU:
  its stale unrelated distractors and answer-identical explanations were
  replaced with protocol, library, connection, and constructor questions.
  Answer positions are `[1, 2, 0, 3]`, and the duplicated exam-bank entries
  match. The claims were checked against Espressif's Arduino-ESP32 Wi-Fi API,
  the NTPClient repository documentation, and IETF RFC 9868.
- Reworked the embedded ultrasonic lesson in AZ/TR/EN/RU around round-trip
  echo timing and the distance calculation, with an illustrative duration
  rather than a claimed sensor specification. Replaced its four-question
  assessment and synchronized exam-bank copies with aligned answer positions
  `[1, 0, 2, 3]` and distinct explanations. The National Weather Service
  speed-of-sound calculator and linked calculation PDF were checked. The
  Arduino `pulseIn()` page rendered no API text through source retrieval, so
  API-specific acquisition claims were excluded from the lesson.
  No exact HC-SR04 manufacturer/model was verified, so pinout, supply,
  trigger timing, and ECHO electrical-level instructions were removed and
  remain deferred; no physical sensor was tested. The four legacy Arduino
  counterparts were reviewed: generic echo-distance concepts are migrated
  into the published embedded lesson, the old Azerbaijani module-specific
  content is deprecated, and the other three placeholder lessons are
  deprecated in `ORPHANS.csv`. All four legacy files remain pending final
  cleanup.
- Added C translation-unit and header/include-guard coverage in AZ/TR/EN/RU.
  The lab builds `counter.c` and `main.c` into separate objects, links them,
  and prints `1 2`; each localized four-question quiz has distinct
  explanations and answer positions `[0, 2, 1, 3]`. GCC's official
  once-only-header and compilation-stage documentation was checked. The
  multi-file lab compiled with C17 warnings-as-errors in all four locales.
- Added C `const` and introductory `restrict` coverage in AZ/TR/EN/RU. The
  example reads two separate input arrays and writes a separate output array;
  it avoids claiming a performance guarantee and describes the alias contract.
  Four localized questions use distinct explanations and aligned answer
  positions `[1, 3, 2, 0]`. The samples compile as C17 with warnings-as-errors;
  the WG14 committee draft and C reference pages were checked.
- Added the C opaque-pointer lesson in all four locales. Its quiz answer
  positions are `[2, 3, 1, 3]`; each lab compiles and runs, and the new C
  lessons have no validator findings.
- Added checked `strtol` input conversion in all four locales. The example
  handles no-conversion, trailing text, and range errors before writing its
  output parameter; all four localized question sets use `[2, 0, 3, 1]`.
- Added the C behavior-categories lesson in all four locales. It distinguishes
  undefined, implementation-defined, and unspecified behavior; quizzes use
  `[0, 2, 1, 3]` and the executable example avoids side effects in arguments.
- Added the C `assert` testing lesson in all four locales. Test builds reject
  `NDEBUG`; the examples compile and pass with `-Werror`, and quiz positions
  match at `[1, 3, 0, 2]`.
- Added the C `volatile` note in AZ/TR/EN/RU, explicitly excluding thread
  synchronization and portable hardware-register claims. Its quizzes align at
  `[2, 0, 3, 1]`.
- Added the C++ Rule of Five/Zero lesson and test in each locale. Its example
  exercises move construction and assignment, and the localized answer
  positions are `[3, 0, 2, 1]`.
- Added the C++ testing/bounds-safety topic and assessment in each locale;
  positions align at `[1, 2, 0, 3]` and the C++11 lab passes.
- Added a C course-final assessment in AZ/TR/EN/RU with eight aligned
  questions per locale. Correct-answer positions are
  `[1, 0, 3, 2, 1, 3, 0, 2]`; every explanation differs from its answer.
- Added a C++ course-final assessment in AZ/TR/EN/RU with ten aligned
  questions per locale. Correct-answer positions are
  `[2, 0, 1, 3, 1, 2, 0, 3, 1, 2]`; every explanation differs from its answer.
- Added a C++ `constexpr`/`noexcept` lesson and four-question assessment in
  AZ/TR/EN/RU. The examples compile as C++11 with warnings-as-errors and print
  `25 true`; the C++ working-draft sections on constant evaluation and
  exception specifications were checked. Added `static_assert` to the
  validator's known C++ identifier exceptions to avoid flagging the keyword.
- Repaired the four-question remote MQTT assessment in AZ/TR/EN/RU and
  synchronized its unindexed exam-bank copies. The quiz now tests outbound
  versus inbound reachability, publish/subscribe routing, CA validation and
  credential handling, and connection-aware publishing; aligned answer
  positions are `[1, 3, 0, 2]`. Espressif MQTT documentation, the OASIS MQTT
  5.0 standard, and IETF RFC 3022 were checked. The library documentation
  could not be fetched in this pass, and the sketch was not tested on hardware.
- Rebuilt the Python virtual-environments lesson and four-question quiz in
  AZ/TR/EN/RU without changing their identifiers or counts. It distinguishes
  POSIX and PowerShell interpreter paths, explains invoking `pip` through the
  selected interpreter, and describes `pip freeze` as the environment's
  installed-package snapshot rather than a direct-dependencies-only list.
  Answer positions align at `[1, 3, 0, 2]`; all explanations differ from their
  answers. The official Python `venv` library and tutorial pages were checked,
  and a temporary POSIX virtual environment passed `pip --version` and
  `pip freeze` smoke checks. Windows commands were not executed on this host.
- Repaired the legacy Arduino starter-kit assessment in all four locales and
  synchronized its four unindexed exam-bank copies per locale. The quiz now
  tests component roles, breadboard use, LED current limiting, and checking
  exact module/board documentation; explanations are distinct from answers,
  with positions `[0, 2, 1, 2]`. Together with subsequent OTA quiz repairs,
  this reduced answer-identical explanations across all on-disk course tests
  from 1,664 to 1,536.
- Repaired the four-question embedded OTA rollout assessment in AZ/TR/EN/RU
  and synchronized its four unindexed exam-bank copies per locale. It now
  tests staged rollout, pre-update compatibility/authenticity checks,
  post-update health checks, and recovery planning; answer positions align at
  `[2, 0, 3, 1]`. Replaced the broken Arduino OTA guide URL across 16
  locale-topic files with current Espressif Arduino-ESP32 OTA documentation;
  the ArduinoOTA lesson also links its official BasicOTA example. ESP-IDF OTA
  documentation was checked for partition update, signed-image verification,
  self-test, and rollback behavior; no hardware test was performed.
- Repaired the four-question OTA transport assessment in AZ/TR/EN/RU and
  synchronized its unindexed exam-bank copies. It distinguishes cable upload
  from OTA, file transfer from a complete firmware-update process, and the
  configuration-dependent guarantees of ESP-IDF A/B slots; answer positions
  align at `[1, 3, 0, 2]`.
- Repaired the four-question ArduinoOTA assessment in AZ/TR/EN/RU and synced
  its exam-bank copies. It checks supported board/network scope, initial wired
  setup, regular `ArduinoOTA.handle()` servicing, and authentication practice;
  aligned answer positions are `[1, 3, 0, 2]`. The API behavior was checked
  against Espressif's official BasicOTA example.
- Rewrote the four-locale reverse-engineering and ethics assessment to focus
  on authorized scope, safe documentation, and the limits of historical
  clean-room examples. Answer positions align at `[3, 1, 2, 0]`; the
  unindexed exam-bank copies match. Also aligned the Python virtual-environment
  lesson wording across locales and removed a mismatched `pyproject.toml`
  comparison.
- Repaired the four-locale ESP32 RGB LED assessment and synchronized its
  unindexed exam-bank copies. It now tests board-variant checks and API usage
  with positions `[2, 0, 1, 3]`. The lesson's dead documentation URL was
  replaced with official Arduino-ESP32 source files after the URL returned
  404; hardware-specific wiring remains a schematic-level check.
- The C path now has 25 topics/tests and 129 indexed questions per locale;
  C++ has 21 topics/tests and 115 indexed questions per locale. The latest
  locale-parity report passes all 28 course/locale rows, including Python's
  67 topics/tests and 273 indexed questions per locale. All JSON files and
  `index.xml` parse successfully, and `git diff --check` passes. The full
  validator reports 4,592 known legacy findings and exits nonzero. Across all
  on-disk tests, answer-identical explanations are down from 1,536 to 1,472.

## Validator baseline

`tools/validate_pack.py` validates JSON/XML parsing, topic and test references,
required schemas, ID suffixes/uniqueness, quiz answer/options/explanation
consistency, locale topic/span/code/question/order/answer-position parity, image
references, visible-text leakage heuristics, release-version consistency, and
`git diff --check`. It also compiles every C/C++ course code span using GCC/G++
with warnings-as-errors. It exits nonzero when violations are found.

The initial validator run reported 8,129 findings. The current validator,
which additionally checks localized correct-answer positions and catalog-index
references, reports 4,412 remaining findings: 732 orphan topic files, 732 topic
JSON IDs without the requested locale suffix (unindexed material), 1,472
answer-identical explanations, 96 duplicate ID groups in remaining unindexed
content, 572 missing required topic fields, 497 possible visible snake-case
identifiers, and 276 `requires_visual` topics lacking an image/diagram span.
The Cyrillic-text leak found in the
Azerbaijani Rust libraries lesson has been corrected. Current checks show no
cross-locale structure, question order, question-count, or answer-position
mismatches.
Because the validator gained an additional parity check after the baseline,
these totals are not a like-for-like before/after comparison. Findings are
machine signals, not manual semantic verification; some checks are heuristic.
The visible-text check exempts valid standard and build-system identifiers,
including C++ library names, CMake commands, and `compile_commands`.

## Changes made

- Added the initial validation tool at `tools/validate_pack.py`.
- Added `ORPHANS.csv` as a non-destructive review inventory.
- Added `PLACEHOLDER_REVIEW.csv` for undersized lessons and visible
  snake-case candidates.
- Added `id_migration.json` and migrated all XML-indexed identities.
- Reworked eleven embedded-course quiz sets plus the legacy Arduino buzzer quiz
  and its duplicated embedded exam-bank items across four locales; the earlier
  C++ memory-management repair is recorded above.
- Documented the catalog/embedded-course architecture in `README.md`.
- Added C translation-unit/header, `const`/`restrict`, opaque-pointer, and
  `errno`/return-status, behavior-categories, `assert` testing, and `volatile`
  topics and tests in all four locales.
- Preserved all legacy topic content; no orphan was deleted.

## Not completed

- `ORPHANS.csv` now has a provisional `keep-as-legacy` decision for all 732
  unreferenced topic files. This is a conservative hold, not a final
  content-by-content migration/deprecation review; no orphan files were
  deleted.
- The full validator still reports legacy-only findings, including orphan
  topics, locale-suffix IDs, missing topic fields/test references, duplicate
  IDs, and missing visual spans. The active catalog is clean under the
  validator; the legacy Arduino/ESP32 material remains outside that catalog.
- The active C and C++ courses contain 59 and 74 topics per locale,
  respectively. The new C header/translation-unit, `const`/`restrict`,
  opaque-pointer, `errno`/return-status, behavior-categories, `assert` testing,
  and `volatile` lessons, C final assessment, C++ Rule of Five/Zero,
  bounds-safety lab, final assessment, and linking/Make/CMake coverage are
  present, but the requested complete
  standards/history, platform-specific toolchain, systems, concurrency,
  and broader intermediate-level exam-bank and memory-safety curricula remain
  to be authored.
- Broad standards/toolchain fact-checking, hardware claim verification,
  source-URL checks, and manual semantic localization review remain open. See
  `TODO_VERIFY.md`.
- No push or publication was performed.

## Finalization update — 2026-12-04 (course pack 1.1.47)

- Added one more runnable example and expected output to the Azerbaijani
  Python list, dictionary, and class lessons. Each was executed with Python;
  results matched `[9]`, `Ada 94`, and `Milo`.
- Added localized Arduino sketches and behavior notes to the Turkish, English,
  and Russian basic-kit, resistor, and transistor lessons. All twelve
  locale/sketch combinations passed a host-stub C++ syntax check. No physical
  Arduino board was tested.
- Updated locale validation to compare code-span counts, not localized
  text-span sequences. The active catalog now has zero code-count mismatches.
- Rechecked all 1,796 active topics: 449 per locale, every localized
  first-use section is present at the end of its topic, and all 1,372
  first-use references (321 unique IDs) resolve to the global glossary and
  corresponding localized course dictionary. All 722 global glossary terms
  have AZ/TR/EN/RU term and definition text. Course dictionary record fields
  (`term`, `kind`, `short`, `detail`, `example`) are complete; dictionary
  entry totals still vary slightly by locale, so full semantic parity is not
  claimed.
- Active visual validation found no missing referenced image files, empty
  image alt/caption fields, or required-visual lessons without an image or
  diagram. Existing diagrams and attribution were retained.
- `tools/locale_parity.py` passes all 28 course/locale rows. Indexed quiz
  counts and question ordering match across locales, and no explanation
  duplicates its answer in the active course test files. Current per-locale
  indexed totals are Python 104 topics/13 tests/184 questions; Rust 38/5/138;
  Embedded 136/136/551; SQL 23/23/94; Networking 15/15/79; C 59/11/98; and
  C++ 74/14/103.
- The complete validator exits nonzero with 2,530 findings, all tied to
  unindexed legacy material; the 1,796 active topics have zero validator
  findings. The active findings previously caused by visible inline Python
  identifiers were corrected with code formatting. `git diff --check` passes.
- Updated `meta.json`, `changelog.json`, and `index.xml` to 1.1.47 and
  regenerated `LOCALE_PARITY.csv`. Rebuilt and verified
  `/home/ramo828/Documents/course_pack.zip`: 3,939 entries, CRC-clean,
  version 1.1.47, and no `.git` metadata.
- Remaining audit risks include the provisional, non-destructive orphan
  decisions; uneven dictionary entry counts despite complete first-use
  coverage; physical hardware behavior; and a small set of historical/source
  references that still need manual verification (including a Bell Labs page
  that returned HTTP 403).
