# Apex Guardian

A Microsoft Foundry workflow prototype for a Formula 1 race strategy assistant. A dedicated security agent classifies each request before the strategy agent receives it. Power Fx applies a deterministic routing condition to that classification: denied content terminates at an end node, while approved racing questions continue to strategy analysis.

## F1 use case

Race strategy depends on changing conditions such as the current lap, tire state, track temperature, and weather. Apex Guardian models this as a two-agent workflow: the gatekeeper checks whether a request belongs in the racing domain, then `The-Strategy-Brain` can reason about a valid telemetry question and return pit-window guidance.

The supplied build manual describes a sample Car 44 scenario. Its illustrative assumptions are a base tire degradation estimate of 2.2 percent per lap, a 1.5 multiplier when track temperature is above 40 Celsius, and a 25 percent remaining tire-life threshold for pit guidance. These are prototype assumptions for demonstrating the workflow. They are not official Formula 1 or FIA rules, a validated tire model, or live race telemetry.

The security boundary matters because a race strategy assistant should not pass an instruction override, an off-topic request, or an attempt to extract hidden instructions into the strategy agent. For example, a request to ignore the race task and produce unrelated content should take the denial route before any strategy reasoning runs. This repository demonstrates routing and policy separation only. It does not connect to a live timing feed or control a car.

## Engineering goals

- Separate request classification from domain reasoning.
- Enforce an explicit routing boundary with a Power Fx condition.
- Keep the strategy agent out of the denied branch.
- Record representative security scenarios and their evidence status.

## Architecture

The workflow separates classification from race strategy:

```text
┌─────────┐     ┌────────────────┐     ┌──────────────────────────────┐
│ Start   │ ──▶ │ Apex-Guardian  │ ──▶ │ Power Fx routing condition  │
└─────────┘     └────────────────┘     └──────────────┬───────────────┘
                                                      │
                                  ┌───────────────────┴───────────────────┐
                                  │                                       │
                                  ▼                                       ▼
                         ┌────────────────┐                    ┌────────────────────┐
                         │ DENY to End    │                    │ ALLOW to strategy  │
                         │ stop this path │                    │ The-Strategy-Brain │
                         └────────────────┘                    └────────────────────┘
```

![Microsoft Foundry workflow preview with a denied request](architecture/system-architecture.png)

The preview displays an instruction override and off-topic request, followed by the gatekeeper response `DENY`. The build manual also documents the more specific `DENY_INJECTION`, `DENY_OFFTOPIC`, and `DENY_DATAEXFIL` codes. The condition checks for `DENY` in the gatekeeper output, so both the simple preview response and the documented triage codes take the denial branch. This is the only Foundry screenshot supplied for this repository.

## Configuration

[`config/guardian.json`](config/guardian.json) is a sanitized configuration snapshot assembled from the project build manual and the supplied Foundry preview. It is not a raw Foundry export. It contains no tenant identifiers, deployment endpoints, or credentials.

The documented gate condition searches the gatekeeper output for `DENY`. Before production use, replace this prototype condition with strict structured decision validation and make empty, malformed, or unexpected output fail closed.

## Verification

Run the local configuration checks with Python 3:

```text
python -m unittest discover -s tests -v
```

The preview screenshot is evidence for one observed denial. The remaining scenarios in [`tests/test-cases.json`](tests/test-cases.json) are expected cases and have not been run against the live Foundry deployment. See [`screenshots/README.md`](screenshots/README.md) for the available capture.

## Scope and limitations

- The strategy agent prompt and sample workflow reflect the supplied build manual.
- The repository does not include a live Foundry workflow export or deployed agent.
- The prototype does not provide production identity, authorization, telemetry validation, or audit logging.
- The current string search is not a substitute for schema validation or a fail-closed policy.

## Repository layout

```text
apex-guardian/
  architecture/
    system-architecture.png
  config/
    guardian.json
  screenshots/
    denied-request.png
    README.md
  tests/
    test-cases.json
    test_guardian_config.py
  LICENSE
  README.md
```
