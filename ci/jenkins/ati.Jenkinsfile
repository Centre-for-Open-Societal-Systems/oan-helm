// ATI (oan-cluster): ati-platform and Commons, delivered from this repository's exact pins by a person, with an admin's
// approval. Nothing here starts on its own: a push to main or a branch scan builds, decides "not started by a person"
// and delivers nothing. Pull requests never deliver.
//
// One build delivers one TARGET with one ACTION (scripts/ci/deliver_ati.sh):
//   TARGET  ati-platform      release ati-platform in infra (charts/ati-platform, published package checked against it)
//           commons-base      release commons in commons (environments/ati/commons-base.chart "<version> <sha256>")
//           commons-services  release commons-services in commons (environments/ati/commons-services.chart, checked
//                             against repository/SHA256SUMS); the images it runs are the pins in
//                             environments/ati/values/commons-services.yaml (consent-management, mds, openg2p-data
//                             publish theirs from main, by digest)
//   ACTION  plan      server-side dry run of the install script (changes nothing; no approval asked)
//           deploy    install script, smoke check; on failure helm rollback to the revision that ran before.
//                     Commons needs BACKUP_REF (the database backup taken for this deploy)
//           rollback  helm rollback to ROLLBACK_REVISION (default: the previous revision), smoke check
//           smoke     smoke check only
// Before deploy and rollback: every GitHub check of this commit must be green (scripts/ci/require_green_checks.sh) and
// an admin approves. The install scripts are the ones ATI was installed with by hand (environments/ati/install/*.sh).
//
// Jenkins: multibranch job Helm-and-Data/oan-helm-ati on Centre-for-Open-Societal-Systems/oan-helm, branch main only,
// defined in ci/jenkins/jobs/oan-helm-ati.xml and created by ci/jenkins/apply-job.sh. Credentials (secret files):
// prod-ati-platform-kubeconfig (ati-platform: cluster-wide rights for istio-system/infra objects) and
// prod-commons-kubeconfig (namespace commons), both for oan-cluster through rancher.ati.gov.et; oan-helm-fork-token.
pipeline {
    agent { label 'oan-ci-deploy' }
    options {
        timestamps()
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '50'))
        timeout(time: 120, unit: 'MINUTES')
    }
    parameters {
        choice(name: 'TARGET', choices: ['commons-services', 'commons-base', 'ati-platform'],
               description: 'What to deliver to ATI (scripts/ci/deliver_ati.sh).')
        choice(name: 'ACTION', choices: ['plan', 'deploy', 'rollback', 'smoke'],
               description: 'plan: server dry run, changes nothing. deploy: install the pinned chart, smoke check, roll back on failure. rollback: to ROLLBACK_REVISION. smoke: check only.')
        string(name: 'BACKUP_REF', defaultValue: '', trim: true,
               description: 'deploy of Commons only: the reference of the Commons database backup taken for this deploy.')
        string(name: 'ROLLBACK_REVISION', defaultValue: '', trim: true,
               description: 'rollback only: the Helm revision to return to (empty: the previous one).')
    }
    stages {
        stage('Decide') {
            when { allOf { branch 'main'; not { changeRequest() } } }
            steps {
                script {
                    def byPerson = !currentBuild.getBuildCauses('hudson.model.Cause$UserIdCause').isEmpty()
                    env.ATI_RUN = byPerson ? 'true' : 'false'
                    currentBuild.description = byPerson ? "${params.ACTION} ${params.TARGET}" : 'not started by a person: nothing delivered'
                    if (byPerson && params.ACTION == 'deploy' && params.TARGET != 'ati-platform' && !params.BACKUP_REF) {
                        error('deploy of Commons needs BACKUP_REF: take the Commons database backup first')
                    }
                    if (byPerson && params.ACTION == 'rollback' && params.ROLLBACK_REVISION && !(params.ROLLBACK_REVISION ==~ /[1-9][0-9]*/)) {
                        error("ROLLBACK_REVISION must be a revision number, not '${params.ROLLBACK_REVISION}'")
                    }
                }
            }
        }
        stage('Checks green') {
            when { allOf { branch 'main'; not { changeRequest() }; expression { env.ATI_RUN == 'true' && params.ACTION in ['deploy', 'rollback'] } } }
            steps {
                withCredentials([usernamePassword(credentialsId: 'oan-helm-fork-token', usernameVariable: 'GH_USER', passwordVariable: 'GH_TOKEN')]) {
                    sh 'bash scripts/ci/require_green_checks.sh Centre-for-Open-Societal-Systems/oan-helm HEAD'
                }
            }
        }
        stage('Approve') {
            when { allOf { branch 'main'; not { changeRequest() }; expression { env.ATI_RUN == 'true' && params.ACTION in ['deploy', 'rollback'] } } }
            steps {
                input message: "${params.ACTION} ${params.TARGET} on ATI from oan-helm ${env.GIT_COMMIT?.take(12)} (BACKUP_REF=${params.BACKUP_REF ?: '-'}, ROLLBACK_REVISION=${params.ROLLBACK_REVISION ?: 'previous'})? This changes ATI prod.",
                      ok: 'Run', submitter: 'admin'
            }
        }
        stage('Deliver') {
            when { allOf { branch 'main'; not { changeRequest() }; expression { env.ATI_RUN == 'true' } } }
            steps {
                withCredentials([file(credentialsId: params.TARGET == 'ati-platform' ? 'prod-ati-platform-kubeconfig' : 'prod-commons-kubeconfig', variable: 'KUBECONFIG')]) {
                    withEnv(["BACKUP_REF=${params.BACKUP_REF}", "ROLLBACK_REVISION=${params.ROLLBACK_REVISION}"]) {
                        sh 'bash scripts/ci/deliver_ati.sh "$TARGET" "$ACTION"'
                    }
                }
            }
            post {
                always { archiveArtifacts artifacts: 'dist/ati-*.json', allowEmptyArchive: true, fingerprint: true }
            }
        }
    }
}
