// Commons on New Dev follows main, the counterpart of ci/jenkins/staging-commons.Jenkinsfile. Every build of main runs, in order:
// scripts/ci/deliver_dev_commons_base.sh for the base release (commons: pinned OpenG2P chart in environments/dev/commons-base.chart,
// --reuse-values over the saved values with environments/dev/values/commons-base.yaml, record commons-base-delivery; it refuses
// a chart version change, which stays a reviewed manual upgrade); scripts/ci/copy_dev_novu_api_key.sh, which copies the Novu API key
// from commons to the registry namespaces (never printed); then
// scripts/ci/deliver_dev_commons.sh, which compares what New Dev runs (ConfigMap commons-services-delivery: pinned chart
// environments/dev/commons-services.chart, sha256 of environments/dev/values/commons-services.yaml and of the secret
// values) with this commit and delivers only when they differ (helm upgrade --reset-values --atomic), then
// scripts/ci/deliver_dev_odk_bootstrap.sh (addons/odk-bootstrap, record odk-bootstrap-delivery) and
// scripts/ci/deliver_dev_oan_messaging.sh (addons/oan-messaging, record oan-messaging-delivery; its image tags are moved by the
// oan-messaging-service and oan-messaging-ui jobs through pull requests). A failed delivery is
// therefore retried by the next build of main. Pull requests never deliver.
//
// One parameter, SEED_NOVU_WORKFLOWS (boolean, default false): a person starts a build with it on to load the Novu workflows once
// (the base chart's job replaces workflows of the same id, so it must not run on every build). It applies to that build only; the
// next build, which sets nothing, renders the job off again (see docs/release/environments.md).
//
// The saved values of the base release (passwords) cannot be rebuilt from git, which is why it is delivered with --reuse-values.
// oan-dashboards is not delivered here: it has no New Dev values in git.
//
// Jenkins: multibranch job oan-helm-dev-commons on Centre-for-Open-Societal-Systems/oan-helm, branch main only,
// defined in ci/jenkins/jobs/oan-helm-dev-commons.xml and created or updated by ci/jenkins/apply-job.sh. Credentials:
// dev-commons-deployer-kubeconfig (environments/dev/rbac/commons-deployer-rbac.yaml) and dev-commons-secret-values (a
// secret file with the values not kept in git; see docs/release/environments.md).
pipeline {
    agent { label 'oan-ci-deploy' }
    parameters {
        booleanParam(name: 'SEED_NOVU_WORKFLOWS', defaultValue: false, description: 'Load the Novu workflows once in this run. Replaces workflows of the same id; leave off for normal runs.')
    }
    options {
        timestamps()
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '30'))
        timeout(time: 60, unit: 'MINUTES')
    }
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
        // The Commons base release comes first: Garage, Novu and the other base services are used by Commons services.
        stage('Deliver Commons base') {
            when { allOf { branch 'main'; not { changeRequest() } } }
            steps {
                withCredentials([file(credentialsId: 'dev-commons-deployer-kubeconfig', variable: 'KUBECONFIG')]) {
                    sh 'bash scripts/ci/deliver_dev_commons_base.sh'
                }
            }
        }
        // The registries read the Novu API key from their own namespace; the base chart writes it in commons only.
        stage('Copy Novu API key') {
            when { allOf { branch 'main'; not { changeRequest() } } }
            steps {
                withCredentials([file(credentialsId: 'dev-commons-deployer-kubeconfig', variable: 'KUBECONFIG')]) {
                    sh 'bash scripts/ci/copy_dev_novu_api_key.sh'
                }
            }
        }
        stage('Deliver Commons services') {
            when { allOf { branch 'main'; not { changeRequest() } } }
            steps {
                withCredentials([
                    file(credentialsId: 'dev-commons-deployer-kubeconfig', variable: 'KUBECONFIG'),
                    file(credentialsId: 'dev-commons-secret-values', variable: 'COMMONS_SECRET_VALUES')
                ]) {
                    sh 'bash scripts/ci/deliver_dev_commons.sh "$COMMONS_SECRET_VALUES"'
                }
            }
        }
        // ODK Central runs in Commons services, so its bootstrap comes after them.
        stage('Deliver ODK bootstrap') {
            when { allOf { branch 'main'; not { changeRequest() } } }
            steps {
                withCredentials([file(credentialsId: 'dev-commons-deployer-kubeconfig', variable: 'KUBECONFIG')]) {
                    sh 'bash scripts/ci/deliver_dev_odk_bootstrap.sh'
                }
            }
        }
        // OAN Messaging uses Commons Keycloak, IAM and PostgreSQL, so it comes last.
        stage('Deliver OAN Messaging') {
            when { allOf { branch 'main'; not { changeRequest() } } }
            steps {
                withCredentials([file(credentialsId: 'dev-commons-deployer-kubeconfig', variable: 'KUBECONFIG')]) {
                    sh 'bash scripts/ci/deliver_dev_oan_messaging.sh'
                }
            }
        }
    }
    post {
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
                        body: "Commons delivery to New Dev failed.\n\nJob:     ${env.JOB_NAME}\nBranch:  ${env.BRANCH_NAME}\nBuild:   #${env.BUILD_NUMBER}\nURL:     ${env.BUILD_URL}\nConsole: ${env.BUILD_URL}console\n\nJenkins"
                    )
                } catch (err) {
                    echo "notification not sent: ${err.message}"
                }
            }
        }
    }
}
