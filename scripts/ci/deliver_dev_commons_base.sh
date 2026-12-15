#!/usr/bin/env bash
# Deliver the Commons base release (commons, chart openg2p-commons-base) to New Dev from this checkout of main.
# Run by ci/jenkins/dev-commons.Jenkinsfile on every build of main, before Commons services. The steps are in
# deliver_commons_base.sh: the pin is environments/dev/commons-base.chart, the overlay
# environments/dev/values/commons-base.yaml, applied with --reuse-values over the saved values.
# SEED_NOVU_WORKFLOWS=true (the Jenkins parameter of the same name) loads the Novu workflows once, in that run only.
set -euo pipefail
exec "$BASH" "$(dirname "${BASH_SOURCE[0]}")/deliver_commons_base.sh" dev
