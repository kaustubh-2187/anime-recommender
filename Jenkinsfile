// checkout scmGit(branches: [[name: '*/main']], extensions: [], userRemoteConfigs: [[credentialsId: 'github-token', url: 'https://github.com/kaustubh-2187/anime-recommender.git']])

pipeline {
    agent any

    stages{
        stage("Cloning from github..."){
            steps{
                script{
                    echo 'Cloning from guthub...'
                    checkout scmGit(branches: [[name: '*/main']], extensions: [], userRemoteConfigs: [[credentialsId: 'github-token', url: 'https://github.com/kaustubh-2187/anime-recommender.git']])
                }
            }
        }
    }
}