/* Requires the Docker Pipeline plugin */
// Used bookworm instead of alpine do to some missing packages
// Full go style testing pipeline in a docker container
pipeline {
    agent { docker { 
            image 'golang:1.27-bookworm' 
            args '-e HOME=/tmp'
        } 
    }

    stages {
        stage('Check Go Installation') {
            steps {
                sh 'go version'
            }
        }
        stage('Build') {
            steps {
                sh 'go build ./...'
            }
        }
        stage('Vet') {
            steps {
                sh 'go vet ./...'
            }
        }
        stage('Test Code') {
            steps {
                // -race due to concurrency nature (even thought its minimal for now)
                sh 'go test -v -race ./...'
            }
        }
        stage('Testing DockerCompose') {
            steps {
                sh 'docker compose up -d'
            }
        }
    }

    // Post Actions to notify the result of the pipeline
    post {
        always {
            echo 'Pipeline Finished'
        }
        success {
            echo 'Success'
        }
        failure {
            echo 'Failed'
        }
        changed {
            echo 'The pipeline had been changed.'
        }
    }
}