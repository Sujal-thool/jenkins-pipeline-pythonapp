
pipeline {
    agent any

    environment {
        SERVER_IP      = '172.31.44.167'
        SSH_CREDENTIAL = 'target-key'
        REPO_URL       = 'https://github.com/Sujal-thool/jenkins-pipeline-pythonapp.git'
        BRANCH         = 'main'
        REMOTE_USER    = 'ec2-user'
        REMOTE_PATH    = '/home/ec2-user/python-app'
        APP_PORT       = '5000'
        APP_NAME       = 'python-app'
    }

    stages {

        stage('Clone Repository') {
            steps {
                git branch: "${BRANCH}", url: "${REPO_URL}"
            }
        }

        stage('Upload Files to Target Server') {
            steps {
                sshagent([SSH_CREDENTIAL]) {
                    sh """
                        ssh -o StrictHostKeyChecking=no ${REMOTE_USER}@${SERVER_IP} 'mkdir -p ${REMOTE_PATH}'

                        scp -o StrictHostKeyChecking=no app.py requirements.txt ${REMOTE_USER}@${SERVER_IP}:${REMOTE_PATH}/
                    """
                }
            }
        }

        stage('Install Dependencies') {
            steps {
                sshagent([SSH_CREDENTIAL]) {
                    sh """
                        ssh -o StrictHostKeyChecking=no ${REMOTE_USER}@${SERVER_IP} '
                            cd ${REMOTE_PATH} &&
                            python3 -m venv venv &&
                            venv/bin/pip install -r requirements.txt
                        '
                    """
                }
            }
        }

        stage('Deploy Python Application') {
            steps {
                sshagent([SSH_CREDENTIAL]) {
                    sh """
                        ssh -o StrictHostKeyChecking=no ${REMOTE_USER}@${SERVER_IP} '
                            sudo systemctl restart ${APP_NAME} &&
                            sudo systemctl is-active ${APP_NAME}
                        '
                    """
                }
            }
        }

        stage('Health Check') {
            steps {
                sshagent([SSH_CREDENTIAL]) {
                    sh """
                        ssh -o StrictHostKeyChecking=no ${REMOTE_USER}@${SERVER_IP} '
                            curl --fail --retry 5 --retry-connrefused --retry-delay 2 http://localhost:${APP_PORT}/health
                        '
                    """
                }
            }
        }
    }

    post {
        success {
            echo 'Application deployed successfully!'
        }
        failure {
            echo 'Deployment failed.'
        }
    }
}
