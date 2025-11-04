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
                // Add any test scripts if needed
            }
        }

        stage('Push to Docker Hub') {
            steps {
                script {
                    withCredentials([usernamePassword(credentialsId: 'dockerhub-creds',
                                                      usernameVariable: 'DOCKERHUB_USER',
                                                      passwordVariable: 'DOCKERHUB_PW')]) {
                        sh """
                            echo $DOCKERHUB_PW | docker login -u $DOCKERHUB_USER --password-stdin
                            docker push ${DOCKER_IMAGE}
                            docker logout
                        """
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
