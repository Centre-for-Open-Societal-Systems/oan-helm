// One application on UAT (ATI's oan-cluster) follows main: merging a release pull request that moves one of its pins
// (environments/ati/<chart>.chart) installs it, through scripts/ci/deliver_uat_app.sh (dry run, database backup, the
// installer in environments/ati/install/, checks). One Jenkins job per application, so a failure of one never holds up or
// hides a release of another; the job's name says which:
//
//   job                      application  namespace   credential (kubeconfig, a secret file)
//   oan-helm-uat-farmer-app  farmer-app   farmer-app  uat-farmer-app-deployer-kubeconfig
//   oan-helm-uat-da-app      da-app       da-app      uat-da-app-deployer-kubeconfig
//
// What a build does (stage 'Decide'):
//   push to main that moved a pin since the previous build   -> deliver
//   any other push or branch scan                            -> nothing
//   first build of the job (nothing to compare with)         -> dry run only; a pin merged before the job existed is
//                                                               reported, and installed by a person with DELIVER
//   started by a person                                      -> dry run, or deliver when DELIVER is ticked
// The comparison is with the previous build, not the last successful one: a failed delivery is never retried by an
// unrelated merge, because a half-finished database migration needs a person. Retry it with DELIVER.
//
// The jobs are multibranch, branch main only, defined in ci/jenkins/jobs/<job>.xml and created or updated by
// ci/jenkins/apply-job.sh. The access behind each credential: environments/ati/rbac/<application>-deployer-rbac.yaml.
def applications = [
    'oan-helm-uat-farmer-app': [name: 'farmer-app', charts: ['oan-farmer-app-service', 'oan-farmer-app-gateway']],
    'oan-helm-uat-da-app'    : [name: 'da-app', charts: ['oan-da-services', 'oan-da-services-gateway', 'oan-da-app-ui']],
]
pipeline {
    agent { label 'oan-ci-deploy' }
    options {
        timestamps()
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '30'))
        timeout(time: 100, unit: 'MINUTES')
    }
    parameters {
        booleanParam(name: 'DELIVER', defaultValue: false, description: 'Builds started by a person: install on UAT. Not ticked: dry run only.')
    }
    stages {
        stage('Decide') {
            when { branch 'main' }
            steps {
                script {
                    // JOB_NAME is <folder>/<job>/<branch>.
                    def application = applications[env.JOB_NAME.tokenize('/')[-2]]
                    if (!application) { error("no application for job ${env.JOB_NAME}") }
                    env.UAT_APP = application.name
                    def byPerson = !currentBuild.getBuildCauses('hudson.model.Cause$UserIdCause').isEmpty()
                    def base = env.GIT_PREVIOUS_COMMIT ?: ''
                    env.RETRY_FAILED = byPerson ? '1' : '0'
                    if (byPerson) {
                        env.UAT_ACTION = params.DELIVER ? 'deliver' : 'dry-run'
                    } else if (base == '') {
                        env.UAT_ACTION = 'dry-run'
                    } else {
                        // An unreadable comparison stops the build: it must neither deliver nor skip a release silently.
                        def pins = application.charts.collect { "environments/ati/${it}.chart" }.join(' ')
                        def moved = sh(returnStdout: true, script: "git diff --name-only ${base} HEAD -- ${pins}").trim()
                        env.UAT_ACTION = moved ? 'deliver' : 'none'
                    }
                    echo "UAT ${env.UAT_APP}: ${env.UAT_ACTION}"
                }
            }
        }
        stage('Checks green') {
            when { allOf { branch 'main'; expression { env.UAT_ACTION == 'deliver' } } }
            steps {
                withCredentials([usernamePassword(credentialsId: 'oan-helm-fork-token', usernameVariable: 'GH_USER', passwordVariable: 'GH_TOKEN')]) {
                    sh 'bash scripts/ci/require_green_checks.sh Centre-for-Open-Societal-Systems/oan-helm HEAD'
                }
            }
        }
        stage('Dry run') {
            when { allOf { branch 'main'; expression { env.UAT_ACTION == 'dry-run' } } }
            steps {
                withCredentials([file(credentialsId: "uat-${env.UAT_APP}-deployer-kubeconfig", variable: 'KUBECONFIG')]) {
                    sh 'DRY=1 bash scripts/ci/deliver_uat_app.sh "$UAT_APP"'
                }
            }
        }
        stage('Deliver to UAT') {
            when { allOf { branch 'main'; expression { env.UAT_ACTION == 'deliver' } } }
            steps {
                withCredentials([file(credentialsId: "uat-${env.UAT_APP}-deployer-kubeconfig", variable: 'KUBECONFIG')]) {
                    sh 'bash scripts/ci/deliver_uat_app.sh "$UAT_APP"'
                }
            }
        }
    }
}
