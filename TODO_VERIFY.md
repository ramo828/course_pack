# Verification work not yet performed

This list records facts and behaviors that have not been independently
verified against primary sources in this audit pass. Do not present them as
confirmed course content until checked.

## Scheduled audit work

1. **C/C++ curriculum:** C translation-unit/header and introductory
   `const`/`restrict`, opaque-pointer, and `strtol`/`errno` error-handling
   lessons and a behavior-categories lesson plus the linking, Make, and CMake
   modules are now added in AZ/TR/EN/RU. C includes an `assert` harness; C++
   has an introductory test and bounds-safety lab. C and C++ now each have an
   indexed four-locale course-final assessment (8 and 10 questions per locale,
   respectively); C++ also has a `constexpr`/`noexcept` module. Continue with
   C/C++ concurrency, deeper safety labs and linker/build diagnosis, and
   remaining systems topics.
2. **Embedded integration:** review linker scripts and Flash/RAM maps in the
   published embedded course, then explain how Arduino builds and ESP-IDF's
   CMake workflow relate to the general lessons. Verify every hardware/API
   claim against the board- or vendor-specific primary documentation first.
3. **Legacy inventory decisions:** manually adjudicate the remaining 732
   orphan topic files in `ORPHANS.csv` against the cataloged embedded curriculum and other
   indexed lessons. Record a per-file keep/migrate/remove decision; do not
   delete files before that review. The catalog continues to publish embedded
   as one course while top-level Arduino/ESP32/FreeRTOS/IoT folders remain
   unpublished legacy material.
   The 80 Python, Embedded, and Networking lessons already listed in published
   course indexes were migrated into `index.xml` and removed from the orphan
   inventory; no lesson files were deleted.
4. **Placeholder and localization review:** inspect the 60 remaining
   undersized files and 497 visible-identifier candidates in
   `PLACEHOLDER_REVIEW.csv`; expand
   or retire content only after a lesson-level decision. Catalog topic/test/
   question/answer-position parity checks currently pass; manual depth and
   localization review remains open. Review the 276 visual requirements and
   continue manual localization review; the validator-detected Cyrillic leak in
   the Azerbaijani Rust libraries lesson has been corrected.
5. **Quiz repair:** continue rewriting answer-identical explanations with
   topic-specific reasoning and plausible distractors; preserve matched
   question structure and answer positions across locales. The latest full
   validator run reports 1,504 answer-identical explanations remaining.
   Embedded quiz sets have been repaired in all four locales; 108 indexed
   embedded explanations per locale still equal their answers; across all
   embedded test files on disk (including the unindexed exam bank), 268 such
   explanations remain per locale. The legacy Arduino test files now have
   100 answer-identical explanations per locale, down from 108 after the
   starter-kit test and bank copies were repaired. The DHT11/DHT22 lesson was
   expanded in all
   four locales, its four-question assessment was rewritten with aligned answer
   positions, and matching unindexed exam-bank items were synchronized. The
   capacitor lesson now has comparable objectives, explanation, worked
   example, common mistakes, and summary in all four locales. Its quiz covers
   charge, part-specific polarity identification, polarized connections, and
   rating checks with answer positions `[0, 0, 2, 2]`; duplicate exam-bank items
   were synchronized. Explanations are no longer answer-identical. BIPM unit
   information and Murata component operating guidance are cited; broader
   hardware-specific verification remains open.
   The formula-practice assessment now aligns unit conversions, Ohm's law,
   equal-resistor voltage division, and power/rating checks in all four
   locales; answer positions are `[1, 2, 3, 0]`, and duplicate exam-bank
   questions were synchronized.
   The AVR `PROGMEM`/`pgm_read_*`/`F()` assessment now tests flash storage,
   size-appropriate reads, supported flash-string output, and platform guards.
   Its four answer positions are `[2, 1, 0, 3]` in every locale, and its
   duplicate exam-bank questions were synchronized.
   The nested `struct`/`class` assessment now tests member composition, default
   access, encapsulation, and type choice with answer positions `[1, 1, 2, 1]`
   in every locale; duplicate exam-bank questions were synchronized.
   The FreeRTOS assessment now tests task stack/priority, appropriate `loop()`
   use, queue-based handoff, and queue-creation assertions; answer positions
   are `[0, 0, 0, 0]` in every locale, and exam-bank copies were synchronized.
   The Wi-Fi assessment now distinguishes STA/AP roles, router-provided
   internet, ESP-NOW's router-free messaging, and SoftAP setup; answer
   positions are `[1, 3, 1, 1]` in every locale, with exam-bank copies synced.
   The deep-sleep assessment now covers power savings, retained RTC state,
   chip-specific wake sources, and restart behavior; answer positions are
   `[2, 0, 0, 2]` in all locales. The JTAG assessment now checks debugger
   capabilities, OpenOCD/GDB roles, breakpoints, and task delays; its aligned
   positions are `[0, 1, 0, 2]`. Both exam banks were synchronized.
   The diode assessment now checks one-way behavior, LED lead conventions,
   diode band markings, and model-specific ratings. Its answer positions are
   `[2, 0, 2, 1]`, and duplicate exam-bank items were synchronized.
   The transistor assessment now covers switching role, BJT/MOSFET control,
   GPIO load limits, and inductive-load protection, with answer positions
   `[3, 0, 2, 1]`; duplicate exam-bank items were synchronized.
   The component-guide assessment now aligns questions about component roles,
   thermistors/inductors, schematic symbols, and datasheet/fuse safety. Its
   answer positions are `[3, 2, 1, 0]`; exam-bank copies were synchronized.
   16×2 LCD lesson was also expanded in all locales; its parallel example and
   I2C assessment now distinguish module-dependent libraries, pin maps, and
   addresses, with duplicate exam-bank items synchronized.
   The photoresistor lesson now teaches a model-neutral voltage divider and
   board-specific raw ADC readings without asserting a universal resistor
   value or converting uncalibrated readings to lux; its four questions and
   exam-bank copies were repaired in all locales.
   The potentiometer lesson now explains its adjustable divider voltage,
   board-specific raw analog readings, and safe connection checks; its four
   questions use aligned answer positions and synchronized exam-bank copies.
   The relay lesson was also expanded in all locales around the Arduino digital
   output interface, with a built-in-LED-only example and no relay/load wiring.
   Exact module input logic, supply needs, and contact ratings remain deferred
   until a specific module is selected and its manufacturer documentation is
   checked.
   The PWM lesson now distinguishes digital PWM from a DAC output and uses a
   documented UNO R3 example; board-specific pin/range differences remain
   explicit. The RGB lesson covers separate channel control, common-anode
   inversion, and per-channel current limiting while deferring exact LED pinout
   and electrical ratings to the selected part's datasheet.
   The servo lesson now uses Arduino's Servo library API with bounded position
   commands; no exact SG90 electrical ratings or mechanical travel are claimed.
   Verify the exact servo datasheet and board/library compatibility before
   connecting hardware. The ultrasonic lesson now covers generic echo timing
   and distance math only; exact HC-SR04-compatible module wiring and pulse
   behavior remain deferred pending the exact product documentation.
   The Arduino button-input lesson and quiz
   were expanded/repaired in all locales, and its duplicate exam-bank items
   were synchronized. The legacy Arduino buzzer lesson and quiz were also
   expanded in all locales, and its duplicate exam-bank items were synchronized;
   these files remain unindexed pending the broader legacy-course decision.
   The digital-I/O and pull-up/debounce lesson quizzes were also repaired and
   their duplicate exam-bank items synchronized; the `millis()` timing quiz
   and exam-bank copies now cover rollover-safe interval checks and timing
   limitations. The Arduino starter-kit quiz was also rewritten with plausible
   component-focused questions and synchronized bank copies. Breadboard lessons
   were expanded in four locales and their assessments now test variable board
   layouts, rail continuity, series current limiting, and pre-power checks.
   Repair order
   remains embedded, then legacy Arduino, then Python. Keep exam-bank parity
   metrics separate from indexed course totals in `LOCALE_PARITY.csv`.
   The four unindexed Python exam banks had 50 cloned explanations each; all
   200 were rewritten and verified. Answer positions have also been aligned
   across matched unindexed Python, Rust, Embedded, SQL, Arduino, ESP32,
   FreeRTOS, and IoT banks. `tools/locale_parity.py` now checks unindexed banks
   for catalog courses; its report passes all 28 locale rows.
6. **Toolchain and source verification:** verify compiler/platform flags,
   ABI/tool output, standards coverage, and pre-existing code/output claims.
   The new toolchain examples were exercised locally with GCC/G++, GNU Make,
   and CMake, but that does not verify behavior on MSVC, Apple Clang, or other
   generators. Resolve the six previously blocked HTTP 403 source checks
   through browser/manual review and confirm redirects and claim support.
   The Wi-Fi portal sources were checked against Espressif's Wi-Fi API and
   official DNSServer example; the broken WebServer documentation URL and
   unverified portal-window claim were removed. The example was not tested on
   hardware. The Zigbee quiz and sources were checked against Espressif's
   H2/C6 SDK introductions and official On/Off example. The current SDK
   introduction lists Zigbee 4.0, while the lesson is titled Zigbee 3.0 and
   links an unpinned example; verify the version scope before claiming exact
   compatibility. The CAN/TWAI lesson uses `driver/twai.h` APIs, while the
   current stable Espressif guide documents the newer `esp_twai` API. Verify
   the intended ESP-IDF version and a matching primary source before claiming
   that example is current; then version-scope or update the sample.
   The Wokwi CI link in the unit-testing lesson was updated and verified; the
   ESP-IDF unit-test documentation confirms target Unity tests and limited
   Linux-host tests for supported components. The 1-Wire library README
   confirms multi-sensor bus use, address-based reads, pull-up guidance, and
   the example API. The linked Analog Devices article and DS18B20 datasheet
   could not be retrieved in this pass (access denied/timeouts); verify
   sensor-identity and electrical/long-cable claims against the manufacturer
   datasheet before further hardware-content changes. The AIoT decision and
   model-pipeline lessons now link the current official LiteRT for
   Microcontrollers overview and conversion documentation; these confirm the
   model conversion and on-device inference workflow. Board-specific support
   still requires separate checks. The ADC lesson now cites Arduino and
   Espressif's official APIs; unverified fixed UNO/ESP32 resolution numbers
   were removed. Confirm exact voltage limits and pin mappings against the
   selected board's documentation before hardware use. The button-input lesson
   was checked against Arduino's official InputPullupSerial and Debounce
   examples and documents the D2-to-GND INPUT_PULLUP topology without fixed
   board-voltage or pull-up-resistor values. Physical board behavior and exact
   built-in LED/pin availability remain untested and board-specific.
   The LED lesson now uses LED_BUILTIN across locales and removes fixed
   resistor-value guidance; its former D9/330-ohm image is no longer referenced
   there. The code compiled and its output levels passed a host-stub test, but
   no physical    board was tested. The pull-up/debounce example's `millis()`
   filter compiled with warnings-as-errors and passed a host-stub check for
   brief and stable transitions; its illustrative 50 ms interval is based on
   Arduino's official Debounce example. No physical board was tested.
   The breadboard lesson now scopes its wiring example to UNO R3, cites
   Arduino's UNO R3 hardware and Blink pages, and its sketch compiled with
   warnings-as-errors and ran with host stubs. No physical board was tested;
   verify contact/rail layout against the exact breadboard model in use.
   The ESP-IDF deep-sleep and JTAG debugging guide pages were checked against
   the corresponding assessment claims; exact board, chip, pin, and probe
   compatibility remains model-specific and is not inferred.
   The remote MQTT quiz is aligned and its claims were checked against
   Espressif MQTT documentation, the OASIS MQTT 5.0 standard, and IETF RFC
   3022. The PubSubClient documentation could not be fetched in this pass, so
   the example's library-version/API compatibility remains unverified; the
   sketch was not tested on a physical board.
   The four-locale OTA rollout assessment was repaired and its exam-bank copies
   synchronized. Espressif's OTA page was checked for partition updates,
   optional signed-image verification, application self-tests, and rollback.
   The old Arduino OTA guide URL returned 404; 16 locale-topic source lists now
   use the current Espressif Arduino-ESP32 OTA page, and the ArduinoOTA lesson
   links the official BasicOTA example. The OTA transport and ArduinoOTA
   assessments were also repaired with their exam-bank copies synchronized;
   API behavior was checked against the BasicOTA example. Staged rollout
   remains operational guidance, not a platform guarantee; no physical update
   test was performed.
   The broken Arduino-ESP32 RGB LED API page was checked and replaced by
   official repository references for the `rgbLedWrite` declaration and a
   board variant. Exact LED hardware and wiring remain board-specific and
   require checking the selected board's schematic.
   The reverse-engineering and ethics assessment was rewritten in all locales
   to reinforce authorized scope and safe documentation without claiming
   universal legal permission; its answer positions are `[3, 1, 2, 0]`, and
   exam-bank copies are synchronized. The Python virtual-environment lesson
   wording is now aligned across locales; its package-list explanation does
   not compare `pip freeze` with `pyproject.toml`.
   The ESP32 RGB LED assessment now checks board-variant/API use with aligned
   positions `[2, 0, 1, 3]`; exam-bank copies are synchronized. Its old
   Arduino-ESP32 documentation URL returned 404 and was replaced by official
   core-header and board-variant source links. No hardware test was performed.
7. **Final quality pass:** human-review AZ/TR/EN/RU terminology, accessibility
   text, diagram/font glyph coverage, and build instructions on Windows,
   Linux, and macOS. Run the package validator and release consistency checks
   after each coherent batch.

## Curriculum gaps explicitly deferred

These are coverage targets, not claims that the current lessons are absent in
every locale. Verify the indexed path and source support before adding or
rewriting a topic; keep any new topic and quiz aligned across AZ/TR/EN/RU.

- **C:** broader `errno` and return-code patterns beyond checked decimal
  parsing; deeper multi-file build and linker diagnosis labs; and deeper
  `restrict` aliasing cases. A four-locale, eight-question course-final
  assessment is now indexed. These
  are deferred because the current 25-lesson path has foundations and toolchain
  introductions but has not had a full
  systems-curriculum review.
- **C++:** ownership graphs and smart-pointer pitfalls; deeper STL algorithm
  practice; name mangling; a safety-first concurrency
  and data-race overview. The Rule of Five/Zero lesson, an introductory
  test/bounds-safety lab, and a four-locale, ten-question course-final
  assessment and a `constexpr`/`noexcept` lesson are now added. The remaining
  list is deferred pending a complete intermediate-track review and
  four-locale lab validation.
- **Python:** packaging/`pyproject.toml`; typing;
  exception hierarchy and custom exceptions; iterators, generators, and
  comprehensions; import/package behavior; deeper path/context-manager I/O;
  advanced OOP choices; debugging, logging, and pytest; security awareness;
  and a standard-library tour. `asyncio` coverage must only be added if the
  catalog claims it. The virtual-environments lesson and four-question quiz
  have been refreshed in all four locales; the official Python `venv` library
  and tutorial documentation were checked. Remaining Python coverage is
  deferred pending indexed-path review.
- **Rust:** practical ownership/borrowing/lifetimes; `Option`/`Result` and
  error handling; traits/generics/derives; collections/iterators/closures;
  crates and Cargo; `Box`/`Rc`/`RefCell`; threads/channels and `Send`/`Sync`;
  unsafe boundaries; and `cargo test`. Async remains optional. Deferred because
  existing topic counts do not establish depth or semantic parity.
- **SQL:** practical relational keys and normalization; joins, grouping,
  subqueries and CRUD; transactions; indexes/`EXPLAIN`; views and constraints;
  parameterized-query safety; and explicit SQLite/MySQL/PostgreSQL dialect
  boundaries. Stored procedures must be dialect-scoped. Deferred until each
  indexed lesson's dialect and source are verified.
- **Networking:** subnetting practice; DHCP/DNS/NAT/VLAN; switching versus
  routing; HTTP/HTTPS and common ports; vendor-neutral small-network labs;
  OS installation/recovery and driver/package troubleshooting; and baseline
  security practices. Deferred pending accuracy checks against protocol and
  OS-vendor documentation.

- Complete feature sets and compiler support for C23/C2y and C++23/C++26 remain
  unverified. The official WG14 page confirms C23 adoption in 2024; the fetched
  C++ working-draft page identifies itself as a draft, not an ISO publication.
- Current GCC, Clang, MSVC, Apple Clang, Arduino, ESP-IDF, Python, Rust, SQL
  database, and graphics-library versions, support tables, flags, and command
  behavior.
- C and C++ history dates, committee milestones, standards terminology, ABI
  details, and compiler-specific claims.
- Company/product language claims, project component languages, notable
  software users, industry usage, and language-popularity survey statistics.
- Hardware-specific ESP32/Arduino claims, board pin capabilities, voltage and
  current limits, ADC/PWM behavior, and API compatibility.
- Exact HC-SR04-compatible module pinout, supply, trigger timing, ECHO logic
  level, and pulse behavior remain unverified because no manufacturer/model
  documentation was identified. The embedded ultrasonic lesson now limits
  itself to the round-trip distance calculation and an illustrative measured
  pulse; verify the exact sensor and board input limits before adding wiring
  instructions or module-specific acquisition code.
- DHT11/DHT22 pinouts, electrical limits, and measurement intervals for the
  exact sensor and breakout variants. The expanded lesson avoids universal
  wiring/specification claims; verify these details from the chosen part's
  manufacturer documentation before hardware use.
- Exact LCD module and board electrical compatibility, contrast wiring, and
  I2C-backpack controller/address/library combinations. The parallel code's
  pin mapping was checked against Arduino's official LiquidCrystal example,
  but no exact module was selected and no physical hardware was tested.
- The exact LDR model's response curve, resistor selection, board analog-input
  limits, and any raw-reading-to-lux calibration. The lesson deliberately
  leaves these hardware-specific values to the selected part and board
  documentation.
- Whether each source supports its lesson claims. All 148 URLs in `meta.json`
  received an HTTP HEAD check: 141 succeeded, six returned HTTP 403 (automated
  access denied), and the Rust Book concurrency URL that returned 404 was
  corrected and verified with a successful page fetch. C/C++ language,
  pointer, array, class, RAII, and standard-library reference pages were also
  fetched during this pass; redirects and claim-by-claim support remain
  unchecked.
- Compiler/runtime validation of all pre-existing code examples and their
  stated output. New C/C++ starter, type, function, array, pointer, RAII, and
  class examples were compiled and run with GCC, but the validator does not yet
  compile or execute code spans.
- Font coverage for Azerbaijani, Turkish, and Cyrillic labels in any newly
  generated diagrams.
- Full human review of Azerbaijani, Turkish, English, and Russian content and
  terminology.
