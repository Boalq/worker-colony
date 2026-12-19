/* Requires the Docker Pipeline plugin */
pipeline {
    agent { docker { 
            image 'golang:1.27.5-alpine3.25' 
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
                sh 'go env CGO_ENABLED'
                sh 'go test -v -race ./...'
            }
        }
    }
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