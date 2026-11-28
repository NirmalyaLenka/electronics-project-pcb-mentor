# Sources, claims, and revision discipline

A useful electronics reference must distinguish what a manufacturer guarantees from what a calculator estimates and what somebody has actually measured.

## Claim categories

- **Datasheet specification:** cite the exact manufacturer's datasheet and the applicable table/section. Check the exact part suffix and package.
- **Standard-based estimate:** name the standard and method, list all key inputs, and explain the limits of the calculation. A curve-fit calculator is not a thermal simulation or design certification.
- **Simulation result:** record tool/version, model assumptions, boundary conditions, and output files.
- **Measured result:** record the hardware revision, instruments and uncertainty when known, firmware/configuration, ambient conditions, and measurement method.
- **Typical hobby-module behaviour:** label it as such. Breakout boards may use different regulators, pull-ups, protection parts, and footprints from one listing to another.

## Component-reference template

For each part, aim to document:

1. Exact manufacturer part number and package, with official product and datasheet links.
2. Function, key features, and when it is or is not a good fit.
3. Recommended supply/logic ranges, absolute maximum cautions, current and thermal limits.
4. Pinout and interface details, including required external components.
5. Package/footprint and PCB layout notes from the manufacturer's land-pattern guidance.
6. Power draw in relevant states and what must be measured on the assembled board.
7. Known substitutions and why they are not automatically drop-in compatible.
8. Last verification date and a note if the datasheet or package variant could not be confirmed.

## Review policy

- Prefer manufacturer datasheets and official reference designs over reseller listings, forums, or copied pinout graphics.
- Do not fabricate citations, part numbers, exact values, board renders, test results, or test badges.
- Do not infer a safe operating limit from an absolute maximum rating.
- When a source cannot be checked, state that limitation and leave the value unresolved instead of filling it with a guess.
- Update the “last verified” date only when the source was actually checked during that review.
