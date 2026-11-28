# Contributing

This repo stays useful only if every number in it traces back to a datasheet,
an IPC/IEC standard, or a measurement someone actually took. Keep that bar for
any contribution.

## Before you open a PR

- **Cite your source.** Any spec, current/voltage figure, or formula needs a
  link or a named document (e.g. "ESP32 datasheet, Current Consumption
  table") in the same paragraph or a footnote.
- **Mark evidence accurately.** Label information as a datasheet specification, calculated estimate, simulation, or measured result. Never imply that a board was fabricated or tested without evidence.
- **Do not generalize safety limits.** Battery charging current must follow the exact cell/pack and charger ratings; do not assume 1C is universally safe.
- **Keep docs and code separate.** Markdown reference pages go in `docs/`;
  runnable code goes in `scripts/` or `tests/`. Don't inline large code blocks
  into a doc page when a linked script will do.
- **Run the test suite** before submitting:
  ```bash
  pip install pytest
  pytest tests/
  ```

## Filing a good issue

- One problem per issue.
- Say what you expected vs. what happened.
- For a hardware question, include the exact part number/module, not just
  "ESP32" or "the sensor."
- For a doc error, quote the line and the correct value with its source.

## Filing a good PR

- Reference the issue it closes (`Closes #123`), if any.
- Keep the diff focused — one topic/page/script per PR.
- Update the relevant table in `README.md` if you add or rename a doc page.
- New reference projects go under `projects/<project-name>/` with a
  `README.md`, schematic/wiring illustration, and a `bom.csv` — follow the existing structure. Mark diagrams as illustrative unless native CAD has been created and checked. A fabricated-board claim needs reproducible evidence.

## Style

- Plain, direct technical writing. No filler, no marketing language, no
  unexplained acronyms on first use.
- Tables for comparable specs; prose for explanation and trade-offs.
- No emoji in documentation.

## Code of conduct

Be precise, be civil, assume good faith. Technical disagreements get
resolved with sources, not seniority.


## Contact

For maintainer questions or corrections, email [carmodbhai@gmail.com](mailto:carmodbhai@gmail.com).
