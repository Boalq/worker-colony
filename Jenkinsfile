/*Jenkinsfile (Declarative Pipeline) */
/* Requires the Docker Pipeline plugin */
pipeline {
    agent { docker { image 'golang:1.27.5-alpine3.25' } }
    stages {
        stage('setup') {
            steps {
                sh "export GOCACHE=\"${WORKSPACE}\""
            }
        }

        stage('build') {
            steps {
                sh 'go version'
                sh 'go test -v ./...'
            }
        }
    }
}