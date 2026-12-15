#!/usr/bin/env bash
# Deliver the Commons base release (commons, chart openg2p-commons-base) to staging from this checkout of main.
# Run by ci/jenkins/staging-commons.Jenkinsfile on every build of main, before Commons services. The steps are in
# deliver_commons_base.sh: the pin is environments/staging/commons-base.chart, the overlay
# environments/staging/values/commons-base.yaml, applied with --reuse-values over the saved values.
set -euo pipefail
exec "$BASH" "$(dirname "${BASH_SOURCE[0]}")/deliver_commons_base.sh" staging
