// Jenkinsfile
pipeline {
  agent any

  environment {
    DOCKERHUB_REPO = "yourdockerhubusername/multi-container-app"
    IMAGE_TAG = "${env.BUILD_ID}"
    REGISTRY = "docker.io"
  }

  stages {
    stage('Checkout') {
      steps {
        checkout scm
      }
    }

    stage('Build image') {
      steps {
        script {
          sh "docker build -t ${DOCKERHUB_REPO}:${IMAGE_TAG} ./app"
        }
      }
    }

    stage('Run tests (smoke)') {
      steps {
        script {
          // Run the container, wait for it, then curl
          sh """
          docker run -d --name ci_test_app -p 5001:5000 ${DOCKERHUB_REPO}:${IMAGE_TAG}
          # wait for the app to boot (simple wait loop)
          COUNTER=0
          until curl -s http://localhost:5001/ >/dev/null 2>&1 || [ $COUNTER -ge 20 ]; do
            echo waiting...
            sleep 1
            COUNTER=$((COUNTER+1))
          done
          curl -s http://localhost:5001/ || (docker logs ci_test_app && exit 1)
          docker rm -f ci_test_app
          """
        }
      }
    }

    stage('Push to Docker Hub') {
      steps {
        withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', passwordVariable: 'DOCKERHUB_PW', usernameVariable: 'DOCKERHUB_USER')]) {
          script {
            sh "echo $DOCKERHUB_PW | docker login -u $DOCKERHUB_USER --password-stdin"
            sh "docker tag ${DOCKERHUB_REPO}:${IMAGE_TAG} ${DOCKERHUB_REPO}:latest"
            sh "docker push ${DOCKERHUB_REPO}:${IMAGE_TAG}"
            sh "docker push ${DOCKERHUB_REPO}:latest"
            sh "docker logout"
          }
        }
      }
    }

    stage('Deploy (optional)') {
      when {
        expression { return env.DEPLOY == 'true' } // set DEPLOY=true in job params if you want
      }
      steps {
        echo "Deploy stage - example: SSH to remote and run docker-compose pull && up"
        // Provide commands or use SSH plugin
      }
    }
  } // stages

  post {
    always {
      echo "Cleaning up local images"
      sh "docker image prune -f || true"
    }
  }
}
