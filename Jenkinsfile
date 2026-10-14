// API Framework pipeline
// Used with: Pipeline script from SCM (Jenkins checks out this repo, then runs this file)

pipeline {
    agent any

    options {
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    parameters {
        string(
            name: 'EMAIL_TO',
            defaultValue: 'mayurmahajan040@gmail.com',
            description: 'Who gets the report email (comma separated)'
        )
        choice(
            name: 'MARKER',
            choices: ['all', 'smoke', 'negative'],
            description: 'Which tests to run (all = every test)'
        )
        string(
            name: 'BASE_URL',
            defaultValue: 'https://dummyjson.com',
            description: 'API base URL to test'
        )
    }

    triggers {
        // Every day at 8 PM India time
        cron('TZ=Asia/Kolkata\n0 20 * * *')
    }

    environment {
        PY     = 'C:/Users/HP/PycharmProjects/WelcomeScreen/API Testing/.venv/Scripts/python.exe'
        ALLURE = 'C:/Users/HP/AppData/Roaming/npm/allure.cmd'
    }

    stages {
        stage('Test') {
            steps {
                script {
                    def m = params.MARKER == 'all' ? '' : "-m ${params.MARKER}"
                    echo "Marker: ${params.MARKER} | Base URL: ${params.BASE_URL}"
                    withEnv(["BASE_URL=${params.BASE_URL}"]) {
                        bat "\"${env.PY}\" -m pytest tests ${m} --junitxml=reports/junit.xml"
                    }
                }
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'reports/junit.xml'

            // Single-file Allure report, so it can be attached to the email
            bat(returnStatus: true, script: "\"${env.ALLURE}\" generate --single-file reports/allure-results -o reports/allure-report --clean")
            bat(returnStatus: true, script: 'copy /Y reports\\allure-report\\index.html reports\\allure-report.html')

            archiveArtifacts artifacts: 'reports/report.html, reports/allure-report.html, reports/junit.xml', allowEmptyArchive: true

            script {
                def result = currentBuild.currentResult
                def ok     = (result == 'SUCCESS')
                def color  = ok ? '#067647' : '#b42318'
                def bg     = ok ? '#ecfdf3' : '#fef3f2'

                def html = """
<div style="margin:0;padding:20px;background:#f4f5f7;font-family:Arial,Helvetica,sans-serif;">
  <table role="presentation" width="600" align="center" cellpadding="0" cellspacing="0" style="width:600px;max-width:100%;background:#ffffff;border:1px solid #e3e6ea;border-radius:8px;overflow:hidden;">
    <tr><td style="background:#1a56db;padding:22px 26px;color:#ffffff;">
      <div style="font-size:20px;font-weight:bold;">API Framework Test Report</div>
      <div style="font-size:13px;margin-top:6px;color:#c7d7fb;">Job: \${JOB_NAME} | Build #\${BUILD_NUMBER}</div>
    </td></tr>
    <tr><td style="padding:22px 26px;color:#2d3748;font-size:14px;">
      <p style="margin:0 0 14px 0;">Hi,</p>
      <p style="margin:0 0 20px 0;">The test run has finished. Overall result:
        <span style="display:inline-block;background:${bg};color:${color};padding:3px 12px;border-radius:12px;font-weight:bold;">${result}</span>
      </p>
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
        <td width="25%" style="padding:4px;">
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#ecfdf3;border:1px solid #abefc6;border-radius:8px;">
            <tr><td align="center" style="padding:14px 4px;">
              <div style="font-size:26px;font-weight:bold;color:#067647;">\${TEST_COUNTS,var="pass"}</div>
              <div style="font-size:12px;color:#067647;">Passed</div>
            </td></tr>
          </table>
        </td>
        <td width="25%" style="padding:4px;">
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#fef3f2;border:1px solid #fecdca;border-radius:8px;">
            <tr><td align="center" style="padding:14px 4px;">
              <div style="font-size:26px;font-weight:bold;color:#b42318;">\${TEST_COUNTS,var="fail"}</div>
              <div style="font-size:12px;color:#b42318;">Failed</div>
            </td></tr>
          </table>
        </td>
        <td width="25%" style="padding:4px;">
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#fffaeb;border:1px solid #fedf89;border-radius:8px;">
            <tr><td align="center" style="padding:14px 4px;">
              <div style="font-size:26px;font-weight:bold;color:#b54708;">\${TEST_COUNTS,var="skip"}</div>
              <div style="font-size:12px;color:#b54708;">Skipped</div>
            </td></tr>
          </table>
        </td>
        <td width="25%" style="padding:4px;">
          <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#eff4ff;border:1px solid #b2ccff;border-radius:8px;">
            <tr><td align="center" style="padding:14px 4px;">
              <div style="font-size:26px;font-weight:bold;color:#1a56db;">\${TEST_COUNTS,var="total"}</div>
              <div style="font-size:12px;color:#1a56db;">Total</div>
            </td></tr>
          </table>
        </td>
      </tr></table>

      <p style="margin:22px 0 6px 0;"><b>Attached reports</b></p>
      <ul style="margin:0 0 20px 18px;padding:0;">
        <li>allure-report.html - Allure report with requests and responses</li>
        <li>report.html - pytest HTML report</li>
      </ul>

      <table role="presentation" cellpadding="0" cellspacing="0" style="margin:6px 0;"><tr>
        <td bgcolor="#1a56db" style="border-radius:6px;">
          <a href="\${BUILD_URL}" style="display:inline-block;padding:11px 22px;color:#ffffff;font-size:14px;font-weight:bold;text-decoration:none;">Open build</a>
        </td>
        <td width="10"></td>
        <td bgcolor="#475467" style="border-radius:6px;">
          <a href="\${BUILD_URL}console" style="display:inline-block;padding:11px 22px;color:#ffffff;font-size:14px;font-weight:bold;text-decoration:none;">Console output</a>
        </td>
      </tr></table>
    </td></tr>
    <tr><td style="background:#f8f9fb;padding:14px 26px;border-top:1px solid #e3e6ea;color:#8a94a6;font-size:12px;">
      Thanks,<br>QA Team
    </td></tr>
  </table>
</div>
"""

                try {
                    emailext(
                        to: params.EMAIL_TO,
                        mimeType: 'text/html',
                        subject: "[${ok ? 'PASSED' : 'FAILED'}] API Framework - Build #${env.BUILD_NUMBER}",
                        body: html,
                        attachmentsPattern: 'reports/allure-report.html, reports/report.html'
                    )
                } catch (err) {
                    echo "Email could not be sent: ${err}"
                }
            }
        }
    }
}
