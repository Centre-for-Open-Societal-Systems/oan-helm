// Commons on staging follows main. The job starts on its own when a push to main (or a branch scan) brings a change under
// environments/staging/; a build started by a person always delivers. Pushes that touch nothing of staging build, decide
// "not relevant" (stage 'Decide') and deliver nothing, so a change meant for New Dev alone never reaches staging by
// itself (ci/jenkins/jobs/oan-helm-staging-commons.xml). Every delivering build of main first runs scripts/ci/deliver_staging_commons_base.sh for the
// base release (commons: pinned OpenG2P chart, --reuse-values with the staging overlay, record commons-base-delivery),
// then scripts/ci/deliver_staging_commons.sh, which
// compares what staging runs (ConfigMap commons-services-delivery: pinned chart, sha256 of the staging values and of
// the secret values) with this commit and delivers only when they differ (helm upgrade --reset-values --atomic). A
// failed delivery is therefore retried by the next build of main. No parameters; pull requests never deliver.
// Last, 'Release candidate for prod' publishes 1.0.0-rc.N (the delivered 1.0.0-dev.N, re-versioned) to repository/main/
// and opens the pull request that moves prod (environments/ati/commons-services.chart; ci/jenkins/prod-commons.Jenkinsfile).
//
// One-time: the first delivery that includes chart 1.0.0-dev.69 also migrates the Partner Management database
// (scripts/migrate-partner-management-db.sql, run by deliver_staging_commons.sh just before the helm upgrade, after a
// pg_dump). It records itself in pm_schema_migrations and is skipped by every later build. The pg_dump is archived with
// that build (pm-backups/); Helm's rollback cannot undo the migration, the dump is the way back. Once staging has
// delivered it, the migration block in deliver_staging_commons.sh and the .sql can be deleted.
//
// Jenkins: multibranch job oan-helm-staging-commons on Centre-for-Open-Societal-Systems/oan-helm, branch main only,
// defined in ci/jenkins/jobs/oan-helm-staging-commons.xml and created or updated by ci/jenkins/apply-job.sh. Credentials: staging-commons-deployer-kubeconfig (environments/staging/rbac/commons-deployer-rbac.yaml) and
// staging-commons-secret-values (a secret file with the values not kept in git; see docs/release/environments.md).
pipeline {
    agent { label 'oan-ci-deploy' }
    options {
        timestamps()
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '30'))
        timeout(time: 60, unit: 'MINUTES')
    }
    stages {
        // Whether this build has anything to deliver. A build started by a person always does. Any other build (a push to
        // main, a scan) does when a commit since the last successful build touched environments/staging/ or when there
        // is no earlier build to compare with. A skipped build is a success, so the next one compares with this commit;
        // a failed delivery is not, so its commits are compared again.
        stage('Decide') {
            when { allOf { branch 'main'; not { changeRequest() } } }
            steps {
                script {
                    def byPerson = !currentBuild.getBuildCauses('hudson.model.Cause$UserIdCause').isEmpty()
                    def base = env.GIT_PREVIOUS_SUCCESSFUL_COMMIT ?: ''
                    def touched = byPerson || base == ''
                    if (!touched) {
                        def names = sh(returnStdout: true, script: "git diff --name-only ${base} HEAD || echo environments/staging/unknown").trim()
                        touched = names.split('\n').any { it.startsWith('environments/staging/') }
                    }
                    env.STAGING_RELEVANT = touched ? 'true' : 'false'
                    echo touched ? 'delivering: started by a person or environments/staging/ changed' : 'nothing under environments/staging/ changed since the last successful build; nothing to deliver'
                }
            }
        }
        stage('Deliver staging') {
            when { allOf { branch 'main'; not { changeRequest() }; expression { env.STAGING_RELEVANT == 'true' } } }
            stages {
                // Nothing is delivered unless every GitHub check of this commit passed (scripts/ci/require_green_checks.sh).
                stage('Checks green') {
                    when { allOf { branch 'main'; not { changeRequest() } } }
                    steps {
                        withCredentials([usernamePassword(credentialsId: 'oan-helm-fork-token', usernameVariable: 'GH_USER', passwordVariable: 'GH_TOKEN')]) {
                            sh 'bash scripts/ci/require_green_checks.sh Centre-for-Open-Societal-Systems/oan-helm HEAD'
                        }
                    }
                }
                // The ECR pull secret first: every later release pulls with commons/ecr-pull-secret.
                stage('Deliver Commons ECR pull secret') {
                    when { allOf { branch 'main'; not { changeRequest() } } }
                    steps {
                        withCredentials([file(credentialsId: 'staging-commons-deployer-kubeconfig', variable: 'KUBECONFIG')]) {
                            sh 'bash scripts/ci/deliver_staging_commons_ecr_pull_secret.sh'
                        }
                    }
                }
                // The base release first: Commons services run on it.
                stage('Deliver Commons base') {
                    when { allOf { branch 'main'; not { changeRequest() } } }
                    steps {
                        withCredentials([file(credentialsId: 'staging-commons-deployer-kubeconfig', variable: 'KUBECONFIG')]) {
                            sh 'bash scripts/ci/deliver_staging_commons_base.sh'
                        }
                    }
                }
                // Rotates the Commons Postgres superuser password when environments/staging/values/
                // commons-postgres-superuser-rotation.yaml names a new rotation.id; otherwise a no-op.
                stage('Rotate Commons Postgres superuser') {
                    when { allOf { branch 'main'; not { changeRequest() } } }
                    steps {
                        withCredentials([file(credentialsId: 'staging-commons-deployer-kubeconfig', variable: 'KUBECONFIG')]) {
                            sh 'bash scripts/ci/deliver_staging_commons_postgres_superuser_rotation.sh'
                        }
                    }
                }
                stage('Deliver Commons services') {
                    when { allOf { branch 'main'; not { changeRequest() } } }
                    steps {
                        withCredentials([
                            file(credentialsId: 'staging-commons-deployer-kubeconfig', variable: 'KUBECONFIG'),
                            file(credentialsId: 'staging-commons-secret-values', variable: 'COMMONS_SECRET_VALUES')
                        ]) {
                            sh 'bash scripts/ci/deliver_staging_commons.sh "$COMMONS_SECRET_VALUES"'
                        }
                    }
                }
                // Partners every registry relies on, onboarded in Partner Management (scripts/ci/deliver_staging_commons_partners.sh,
                // record commons-partners-delivery). After Commons services, which run Partner Management and Keycloak.
                stage('Deliver Commons partners') {
                    when { allOf { branch 'main'; not { changeRequest() } } }
                    steps {
                        withCredentials([file(credentialsId: 'staging-commons-deployer-kubeconfig', variable: 'KUBECONFIG')]) {
                            sh 'bash scripts/ci/deliver_staging_commons_partners.sh'
                        }
                    }
                }
                // ODK Central's test-submission app user for each registry, kept in Secrets in commons
                // (scripts/ci/deliver_staging_commons_odk_bootstrap.sh, record odk-bootstrap-delivery). After Commons
                // services, which run ODK Central and Keycloak.
                stage('Deliver ODK bootstrap') {
                    when { allOf { branch 'main'; not { changeRequest() } } }
                    steps {
                        withCredentials([file(credentialsId: 'staging-commons-deployer-kubeconfig', variable: 'KUBECONFIG')]) {
                            sh 'bash scripts/ci/deliver_staging_commons_odk_bootstrap.sh'
                        }
                    }
                }
                // The OAN staging Helm repository in Rancher (scripts/ci/deliver_staging_rancher_repo.sh).
                stage('Register OAN Helm repository in Rancher') {
                    when { allOf { branch 'main'; not { changeRequest() } } }
                    steps {
                        withCredentials([file(credentialsId: 'staging-commons-deployer-kubeconfig', variable: 'KUBECONFIG')]) {
                            sh 'bash scripts/ci/deliver_staging_rancher_repo.sh'
                        }
                    }
                }
                // OAN Messaging: service, database on the shared PostgreSQL, staff console, Keycloak client, role and tile
                // (scripts/ci/deliver_staging_oan_messaging.sh, record oan-messaging-delivery).
                stage('Deliver OAN Messaging') {
                    when { allOf { branch 'main'; not { changeRequest() } } }
                    steps {
                        withCredentials([file(credentialsId: 'staging-commons-deployer-kubeconfig', variable: 'KUBECONFIG')]) {
                            sh 'bash scripts/ci/deliver_staging_oan_messaging.sh'
                        }
                    }
                }
                // Staging runs this Commons services version: its release candidate 1.0.0-rc.N is the same archive
                // re-versioned (scripts/ci/commons_promotion.py cut-rc), published to repository/main/
                // (publish_chart.py --release-candidate), then proposed for prod: the pull request that moves
                // environments/ati/commons-services.chart. A person merges it; ci/jenkins/prod-commons.Jenkinsfile then
                // runs a dry run and waits for an admin. Exit 4 from either script: already published or proposed (a rerun).
                // A failure here leaves staging delivered: the build is UNSTABLE.
                stage('Release candidate for prod') {
                    when { allOf { branch 'main'; not { changeRequest() } } }
                    steps {
                        catchError(buildResult: 'UNSTABLE', stageResult: 'UNSTABLE') {
                            withCredentials([usernamePassword(credentialsId: 'oan-helm-fork-token', usernameVariable: 'GH_USER', passwordVariable: 'GH_TOKEN')]) {
                                sh '''
                                  set -eu
                                  dev=$(tr -d '[:space:]' < environments/staging/commons-services.chart)
                                  # The commit that released the dev archive: the same on every rerun, so a rerun of the
                                  # publish is recognised (exit 4). Needs the full history of the checkout.
                                  source=$(git log --diff-filter=A -1 --format=%H -- "repository/openg2p-commons-services-$dev.tgz")
                                  [ -n "$source" ] || { echo "no commit added repository/openg2p-commons-services-$dev.tgz (shallow checkout?)" >&2; exit 1; }
                                  rm -rf rc-chart
                                  archive=$(python3 scripts/ci/commons_promotion.py cut-rc "$dev" rc-chart --source-commit "$source")
                                  status=0
                                  python3 scripts/ci/publish_chart.py "$archive" --release-candidate || status=$?
                                  case $status in 0|4) ;; *) exit "$status" ;; esac
                                  rc=$(basename "$archive" .tgz); rc=${rc#openg2p-commons-services-}
                                  status=0
                                  python3 scripts/ci/commons_promotion.py propose-pin ati "$rc" || status=$?
                                  case $status in 0|4) ;; *) exit "$status" ;; esac
                                '''
                            }
                        }
                    }
                }
            }
        }
    }
    post {
        always {
            archiveArtifacts artifacts: 'pm-backups/*.sql.gz', allowEmptyArchive: true
        }
        failure {
            script {
                // Mail the DevOps list and the commit author, as the registry pipelines do; a controller without SMTP
                // must not hide the failure.
                try {
                    def author = ''
                    try { author = sh(script: "git log -1 --pretty=format:'%ae'", returnStdout: true).trim() } catch (ignored) { author = '' }
                    def recipients = ['simretyibeltal@gmail.com', 'pavanns.ns@gmail.com']
                    if (author && !author.contains('noreply')) { recipients = [author] + recipients }
                    mail(
                        to: recipients.unique().join(', '),
                        subject: "Build FAILED: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                        body: "Commons delivery to staging failed.\n\nJob:     ${env.JOB_NAME}\nBranch:  ${env.BRANCH_NAME}\nBuild:   #${env.BUILD_NUMBER}\nURL:     ${env.BUILD_URL}\nConsole: ${env.BUILD_URL}console\n\nJenkins"
                    )
                } catch (err) {
                    echo "notification not sent: ${err.message}"
                }
            }
        }
    }
}
