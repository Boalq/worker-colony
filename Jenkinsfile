/*Jenkinsfile (Declarative Pipeline) */
/* Requires the Docker Pipeline plugin */
pipeline {
    agent any

    tools {
        go '1.23'
    }

    stages {
        stage('build') {
            sh 'go version'
            sh 'go test ./...'
        }
    }
}