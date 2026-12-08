# Apex Guardian

A Microsoft Foundry workflow prototype that places a deterministic security gate in front of an F1 strategy agent. The gate classifies requests and routes denied content to an end node before the strategy agent runs.

## Engineering goals

- Separate request classification from domain reasoning.
- Enforce an explicit routing boundary with a Power Fx condition.
- Keep the strategy agent out of the denied branch.
- Record representative security scenarios and their evidence status.

## Architecture

The supplied Foundry preview shows this workflow:

`Start -> Apex-Guardian -> If / else condition`

- A denial code routes to `End`.
- An approved racing request routes to `The-Strategy-Brain`.

![Microsoft Foundry workflow preview with a denied request](architecture/system-architecture.png)

The preview displays a prompt injection style off-topic request and the gatekeeper response `DENY`. The build manual also documents the more specific `DENY_INJECTION`, `DENY_OFFTOPIC`, and `DENY_DATAEXFIL` codes. The preview is the only Foundry screenshot supplied for this repository.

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
