// Commons services on prod (ATI's oan-cluster), the last step of New Dev -> staging -> prod (scripts/ci/commons_promotion.py).
// Prod runs only release candidates 1.0.0-rc.N: the dev build staging delivered, re-versioned and published to
// repository/main/ by ci/jenkins/staging-commons.Jenkinsfile, which then opens the pull request that moves
// environments/ati/commons-services.chart. Merging that pull request starts this job:
//
//   Decide        a build started by a person, or a push to main that changed the prod pin, values or retired keys
//   Checks green  every GitHub check of this commit passed (scripts/ci/require_green_checks.sh)
//   Dry run       scripts/ci/deliver_prod_commons.sh with DRY_RUN=1: cluster, chart and values checks, the server dry run
//                 and the objects the upgrade adds, removes and changes. Nothing changes on ATI.
//   Approve       waits for a user in the 'admin' group, who gives PROD_BACKUP_REF: the dumps of the commons-services
//                 databases on the commons-db VM taken for this deploy (environments/ati/COMMONS.md, "Delivery").
//   Deliver       the same script without DRY_RUN: Partner Management migration when needed, then
//                 helm upgrade --reset-values --atomic, and the record ConfigMap commons-services-delivery.
//
// ATI allows only the Jenkins controller's address, so the stages that reach the cluster run on the built-in node's label
// 'ati-prod-deploy', as the registries' prod deploys do; helm and kubectl run there from pinned images.
//
// Jenkins: multibranch job Helm-and-Data/oan-helm-prod-commons on Centre-for-Open-Societal-Systems/oan-helm, branch main
// only, defined in ci/jenkins/jobs/oan-helm-prod-commons.xml and created or updated by ci/jenkins/apply-job.sh.
// Credentials: prod-commons-kubeconfig (the ATI kubeconfig of the Commons deployer, exactly one cluster) and
// oan-helm-fork-token (read-only use here: the GitHub check status).
pipeline {
    agent none
    options {
        timestamps()
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '30'))
    }
    stages {
        stage('Decide') {
            when { allOf { branch 'main'; not { changeRequest() } } }
            agent { label 'ati-prod-deploy' }
            steps {
                script {
                    def byPerson = !currentBuild.getBuildCauses('hudson.model.Cause$UserIdCause').isEmpty()
                    def base = env.GIT_PREVIOUS_SUCCESSFUL_COMMIT ?: ''
                    def touched = byPerson
                    if (!touched && base) {
                        def names = sh(returnStdout: true, script: "git diff --name-only ${base} HEAD || echo environments/ati/commons-services.chart").trim()
                        def watched = ['environments/ati/commons-services.chart', 'environments/ati/commons-services.retired-keys',
                                       'environments/ati/values/commons-services.yaml', 'environments/ati/values/hosts/commons-services.yaml',
                                       'environments/ati/values/domain.yaml']
                        touched = names.split('\n').any { it in watched }
                    }
                    // No earlier build: the first build after the job is created only records the commit.
                    env.PROD_RELEVANT = touched ? 'true' : 'false'
                    echo touched ? 'prod delivery: started by a person or the prod pin or values changed' : 'nothing of Commons services prod changed; nothing to deliver'
                }
            }
        }
        stage('Prod') {
            when { allOf { branch 'main'; not { changeRequest() }; expression { env.PROD_RELEVANT == 'true' } } }
            stages {
                stage('Checks green') {
                    agent { label 'ati-prod-deploy' }
                    steps {
                        withCredentials([usernamePassword(credentialsId: 'oan-helm-fork-token', usernameVariable: 'GH_USER', passwordVariable: 'GH_TOKEN')]) {
                            sh 'bash scripts/ci/require_green_checks.sh Centre-for-Open-Societal-Systems/oan-helm HEAD'
                        }
                    }
                }
                stage('Dry run') {
                    agent { label 'ati-prod-deploy' }
                    options { timeout(time: 30, unit: 'MINUTES') }
                    steps {
                        script { env.PROD_VERSION = readFile('environments/ati/commons-services.chart').trim() }
                        withCredentials([file(credentialsId: 'prod-commons-kubeconfig', variable: 'KUBECONFIG')]) {
                            sh 'DRY_RUN=1 bash scripts/ci/deliver_prod_commons.sh'
                        }
                    }
                }
                stage('Approve') {
                    // No agent: waiting holds no executor. Unanswered for 3 days, the build is aborted and nothing changed.
                    options { timeout(time: 3, unit: 'DAYS') }
                    steps {
                        script {
                            def version = env.PROD_VERSION
                            env.PROD_BACKUP_REF = input(
                                message: "Deliver Commons services ${version} to prod (ATI)? Read the dry run above first.",
                                ok: 'Deliver', submitter: 'admin',
                                parameters: [string(name: 'PROD_BACKUP_REF', defaultValue: '',
                                    description: 'The backup of the commons-services databases taken for this deploy (environments/ati/COMMONS.md, "Delivery").')]
                            ).trim()
                            if (!env.PROD_BACKUP_REF) {
                                error('PROD_BACKUP_REF is empty: take the backup first; nothing was changed')
                            }
                            currentBuild.description = "Commons services ${version} (backup ${env.PROD_BACKUP_REF})"
                        }
                    }
                }
                stage('Deliver') {
                    agent { label 'ati-prod-deploy' }
                    options { timeout(time: 60, unit: 'MINUTES') }
                    steps {
                        withCredentials([file(credentialsId: 'prod-commons-kubeconfig', variable: 'KUBECONFIG')]) {
                            sh 'bash scripts/ci/deliver_prod_commons.sh'
                        }
                    }
                }
            }
        }
    }
    post {
        failure {
            script {
                try {
                    mail(
                        to: 'simretyibeltal@gmail.com, pavanns.ns@gmail.com',
                        subject: "Build FAILED: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                        body: "Commons delivery to prod (ATI) failed.\n\nJob:     ${env.JOB_NAME}\nBuild:   #${env.BUILD_NUMBER}\nURL:     ${env.BUILD_URL}\nConsole: ${env.BUILD_URL}console\n\nJenkins"
                    )
                } catch (err) {
                    echo "notification not sent: ${err.message}"
                }
            }
        }
    }
}
