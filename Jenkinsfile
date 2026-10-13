pipeline {
    agent any

    options {
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    parameters {
        choice(
            name: 'MARKER',
            choices: ['all', 'smoke', 'negative'],
            description: 'Kaunse tests chalane hain (all = sab)'
        )
        string(
            name: 'EMAIL_TO',
            defaultValue: '',
            description: 'Report email recipients, comma separated (khali = email nahi)'
        )
    }

    triggers {
        // Repo mai change aaye to build (har ~5 min mai check)
        pollSCM('H/5 * * * *')
    }

    environment {
        VENV_PY = '.venv\\Scripts\\python.exe'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                bat 'if not exist .venv python -m venv .venv'
                bat '%VENV_PY% -m pip install -r requirements.txt'
            }
        }

        stage('Test') {
            steps {
                script {
                    def markerArg = params.MARKER == 'all' ? '' : "-m ${params.MARKER}"
                    bat "%VENV_PY% -m pytest tests ${markerArg} --junitxml=reports/junit.xml"
                }
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'reports/junit.xml'
            archiveArtifacts artifacts: 'reports/report.html, reports/junit.xml', allowEmptyArchive: true

            script {
                if (params.EMAIL_TO?.trim()) {
                    emailext(
                        to: params.EMAIL_TO,
                        mimeType: 'text/html',
                        subject: "API Framework - ${currentBuild.currentResult} - #${env.BUILD_NUMBER}",
                        body: '''
                            <h3>API Framework Test Report</h3>
                            <table border="1" cellpadding="6" cellspacing="0">
                              <tr><td>Result</td><td><b>${BUILD_STATUS}</b></td></tr>
                              <tr><td>Passed</td><td>${TEST_COUNTS,var="pass"}</td></tr>
                              <tr><td>Failed</td><td>${TEST_COUNTS,var="fail"}</td></tr>
                              <tr><td>Skipped</td><td>${TEST_COUNTS,var="skip"}</td></tr>
                              <tr><td>Total</td><td>${TEST_COUNTS,var="total"}</td></tr>
                            </table>
                            <p><a href="${BUILD_URL}">Build</a> | <a href="${BUILD_URL}artifact/reports/report.html">HTML report</a></p>
                        '''
                    )
                }
            }
        }
        failure {
            echo 'Tests FAIL hue, Console Output / report dekho'
        }
    }
}
