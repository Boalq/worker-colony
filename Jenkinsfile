/*Jenkinsfile (Declarative Pipeline) */
/* Requires the Docker Pipeline plugin */
pipeline {
    agent { docker { image 'golang:1.27.5-alpine3.25' } }
    stages {
        stage('build') {
            steps {
                checkout scm
                sh 'go version'
                // sh 'go test ./internal/memory-storage/memory_test.go'
            }
        }
    }
}3