/*Jenkinsfile (Declarative Pipeline) */
/* Requires the Docker Pipeline plugin */
pipeline {
    agent { docker { 
            image 'golang:1.27.5-alpine3.25' 
            args '-e HOME=/tmp'
        } 
    }

    stages {
        stage('build') {
            steps {
                sh 'go version'
                sh 'go test -v ./...'
            }
        }
    }
}