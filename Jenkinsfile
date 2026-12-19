/*Jenkinsfile (Declarative Pipeline) */
/* Requires the Docker Pipeline plugin */
pipeline {
    agent { docker { 
            image 'golang:1.27.5-alpine3.25' 
            args '-e HOME=/tmp -e GOCACHE=/tmp/.cache/go-build -e GOMODCACHE=/tmp/.cache/go-mod'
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