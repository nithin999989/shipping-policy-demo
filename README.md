# Shipping quotes · DevGuard policy demo

[![Shipping CI](https://github.com/nithin999989/shipping-policy-demo/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/nithin999989/shipping-policy-demo/actions/workflows/ci.yml)

**Can a change pass every unit test and still fail code review?** This Python service charges 500 cents for the first kilogram, 125 cents per additional started kilogram and 400 cents for express delivery. Changing how it logs a quote leaves all four pricing tests green. It still breaks the team's [logging policy](devguard.yaml).

| [Compare branches](https://github.com/nithin999989/shipping-policy-demo/compare/main...violation) | Local tests | CI policy gate |
| --- | --- | --- |
| [main](https://github.com/nithin999989/shipping-policy-demo/actions?query=branch%3Amain) uses logger.info | 4 pass | Pass, then run tests |
| [violation](https://github.com/nithin999989/shipping-policy-demo/actions?query=branch%3Aviolation) uses print | 4 pass | Fail on line 12, skip downstream tests |

The [GitHub workflow](.github/workflows/ci.yml) mounts this repository in the published [DevGuard Harness image](https://github.com/nithin999989/devguard-harness). The scanner reports a warning for print. Setting PLUGIN_FAIL_ON to warn makes that warning blocking. Open the run summary to see the location, or download the JUnit, SARIF and text reports from Artifacts.

## Run both checks independently

From the repository root with Docker and Python 3.12 installed, run in PowerShell or Bash.

```sh
python -m unittest discover -s tests -v
docker run --rm -v "${PWD}:/workspace" -e PLUGIN_PATH=src -e PLUGIN_FAIL_ON=warn -e PLUGIN_FORMAT=console ghcr.io/nithin999989/devguard-harness:0.1.0
```

Repeat on the violation branch. Restore logger.info in [shipping.py](src/shipping.py) to clear the finding.

## Harness setup

Import the [Harness Platform plugin pipeline](.harness/pipeline.yaml) and supply project, source and registry connector inputs. For Harness Open Source use the [Gitness Run step](.harness/gitness.yaml) with a checked-out repository. These examples run the logging gate. GitHub Actions also runs the tests. Configure protected branch requirements separately.
