pipeline {
    agent any

    environment {
        DOCKER_IMAGE = "gbdev5/assignment5:${BUILD_NUMBER}"
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', credentialsId: 'github-creds', url: 'https://github.com/Ganeshiiitdwd/Assignment5'
            }
        }

        stage('Build image') {
            steps {
                script {
                    sh "docker build -t ${DOCKER_IMAGE} ./app"
                }
            }
        }

        stage('Run tests (smoke)') {
            steps {
                echo 'Running tests...'
                // Add test commands if needed, e.g.
                // sh "docker run --rm ${DOCKER_IMAGE} pytest"
            }
        }

        stage('Push to Docker Hub') {
            when {
                expression { currentBuild.currentResult == 'SUCCESS' }
            }
            steps {
                script {
                    withDockerRegistry([credentialsId: 'dockerhub-creds', url: 'https://index.docker.io/v1/']) {
                        sh "docker push ${DOCKER_IMAGE}"
                    }
                }
            }
        }
    }

    post {
        always {
            echo 'Cleaning up local images'
            sh 'docker image prune -f || true'
        }
    }
}
