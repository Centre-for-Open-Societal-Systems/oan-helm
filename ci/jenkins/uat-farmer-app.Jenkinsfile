// The farmer app on UAT (ATI's oan-cluster, namespace farmer-app) follows main: merging a release pull request that moves
// environments/ati/oan-farmer-app-service.chart or oan-farmer-app-gateway.chart installs it, through
// scripts/ci/deliver_uat_farmer_app.sh (dry run, database backup, environments/ati/install/farmer-app.sh, checks).
//
// What a build does (stage 'Decide'):
//   push to main that moved a pin since the previous build   -> deliver
//   any other push or branch scan                            -> nothing
//   first build of the job (nothing to compare with)         -> dry run only
//   started by a person                                      -> dry run, or deliver when DELIVER is ticked
// The comparison is with the previous build, not the last successful one: a failed delivery is never retried by an
// unrelated merge, because a half-finished database migration needs a person. Retry it with DELIVER.
//
// Jenkins: multibranch job oan-helm-uat-farmer-app, branch main only, defined in
// ci/jenkins/jobs/oan-helm-uat-farmer-app.xml and created or updated by ci/jenkins/apply-job.sh. Credential:
// uat-farmer-app-deployer-kubeconfig (environments/ati/rbac/farmer-app-deployer-rbac.yaml).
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
                    def byPerson = !currentBuild.getBuildCauses('hudson.model.Cause$UserIdCause').isEmpty()
                    def base = env.GIT_PREVIOUS_COMMIT ?: ''
                    if (byPerson) {
                        env.UAT_ACTION = params.DELIVER ? 'deliver' : 'dry-run'
                    } else if (base == '') {
                        env.UAT_ACTION = 'dry-run'
                    } else {
                        // An unreadable comparison stops the build: it must neither deliver nor skip a release silently.
                        def moved = sh(returnStdout: true, script: "git diff --name-only ${base} HEAD -- environments/ati/oan-farmer-app-service.chart environments/ati/oan-farmer-app-gateway.chart").trim()
                        env.UAT_ACTION = moved ? 'deliver' : 'none'
                    }
                    echo "UAT farmer app: ${env.UAT_ACTION}"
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
                withCredentials([file(credentialsId: 'uat-farmer-app-deployer-kubeconfig', variable: 'KUBECONFIG')]) {
                    sh 'DRY=1 bash scripts/ci/deliver_uat_farmer_app.sh'
                }
            }
        }
        stage('Deliver to UAT') {
            when { allOf { branch 'main'; expression { env.UAT_ACTION == 'deliver' } } }
            steps {
                withCredentials([file(credentialsId: 'uat-farmer-app-deployer-kubeconfig', variable: 'KUBECONFIG')]) {
                    sh 'bash scripts/ci/deliver_uat_farmer_app.sh'
                }
            }
        }
    }
}
