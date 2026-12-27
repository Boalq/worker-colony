/* Requires the Docker Pipeline plugin */
// Used bookworm instead of alpine do to some missing packages
// Go Unit Tests & Build combined with Integration pytests
pipeline {
    agent none

    stages {
        // Unit Test and Build 
        stage('Go Build & Test') {
            agent {
                docker {
                    image 'golang:1.27-bookworm'
                    args '-e HOME=/tmp'
                }
            }
            steps {
                checkout scm
                sh 'go version'
                sh 'go build -o app ./cmd/server'
                sh 'go vet ./...'
                // -race due to concurrency nature (even thought its minimal for now)
                sh 'go test -v -race ./...'
                stash name: 'go-binary', includes: 'app'
            }
        }
        // Running Pytest tests that, under dir -> ./pytest
        // In this case a integration Case
        stage('Pytest') {
            agent { docker { 
                image 'python:3.13-slim' 
                args '-e HOME=/tmp'    
            } }
            steps {
                checkout scm
                unstash 'go-binary'
                sh '''
                    pip install --no-cache-dir -r pytest/requirements.txt
                    ./app &
                    python3 -m pytest pytest
                '''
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