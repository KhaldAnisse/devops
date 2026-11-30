pipeline {
    agent any

    options {
        // On fait le checkout nous-mêmes dans le stage "Connection"
        skipDefaultCheckout(true)
        disableConcurrentBuilds()
    }

    parameters {
        string(name: 'APERCU_SECONDES', defaultValue: '60',
               description: "Durée (s) pendant laquelle l'app reste visible sur http://localhost:8502 au stage Streamlit")
    }

    environment {
        VENV         = 'venv'
        IMAGE_NAME   = 'moyenne-streamlit'
        CONTAINER    = 'moyenne-streamlit'
        APP_PORT     = '8501'   // port de l'application déployée (Docker)
        PREVIEW_PORT = '8502'   // port de l'aperçu pendant le stage Streamlit
    }

    stages {

        stage('Connection') {
            steps {
                echo 'Connexion à GitHub et récupération du code...'
                checkout scm
                sh 'git log -1 --pretty=format:"Dernier commit : %h par %an - %s%n"'
            }
        }

        stage('Run') {
            steps {
                sh '''
                    python3 -m venv "$VENV"
                    . "$VENV/bin/activate"
                    pip install --quiet --upgrade pip
                    pip install --quiet -r requirements.txt
                    python main.py
                '''
            }
        }

        stage('Streamlit') {
            steps {
                sh '''
                    . "$VENV/bin/activate"
                    nohup streamlit run app.py \
                        --server.port "$PREVIEW_PORT" \
                        --server.address 0.0.0.0 \
                        --server.headless true > streamlit.log 2>&1 &
                    echo $! > streamlit.pid

                    # Attendre que l'app réponde
                    for i in $(seq 1 30); do
                        if curl -sf "http://localhost:$PREVIEW_PORT/_stcore/health" > /dev/null; then
                            echo "Streamlit OK -> ouvre http://localhost:$PREVIEW_PORT"
                            break
                        fi
                        sleep 1
                    done
                    curl -sf "http://localhost:$PREVIEW_PORT/_stcore/health" > /dev/null || { cat streamlit.log; exit 1; }

                    # Laisser l'app ouverte quelques secondes pour la consulter
                    sleep "${APERCU_SECONDES:-60}"
                '''
            }
            post {
                always {
                    sh 'if [ -f streamlit.pid ]; then kill $(cat streamlit.pid) 2>/dev/null || true; rm -f streamlit.pid; fi'
                }
            }
        }

        stage('Test') {
            steps {
                sh '''
                    . "$VENV/bin/activate"
                    mkdir -p rapports
                    pytest -v --junitxml=rapports/tests.xml
                '''
            }
            post {
                always {
                    junit allowEmptyResults: true, testResults: 'rapports/tests.xml'
                }
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker build -t "$IMAGE_NAME:$BUILD_NUMBER" -t "$IMAGE_NAME:latest" .

                    # Remplacer l'ancien conteneur s'il existe
                    docker rm -f "$CONTAINER" 2>/dev/null || true
                    docker run -d --name "$CONTAINER" --restart unless-stopped \
                        -p "$APP_PORT:8501" "$IMAGE_NAME:latest"

                    # Vérifier que l'app répond dans le conteneur
                    for i in $(seq 1 30); do
                        if docker exec "$CONTAINER" python -c "import urllib.request; urllib.request.urlopen('http://localhost:8501/_stcore/health')" 2>/dev/null; then
                            echo "Application déployée -> http://localhost:$APP_PORT"
                            exit 0
                        fi
                        sleep 2
                    done
                    echo "Le conteneur ne répond pas :"
                    docker logs "$CONTAINER"
                    exit 1
                '''
            }
        }
    }

    post {
        success { echo "Pipeline réussi. Application : http://localhost:${APP_PORT}" }
        failure { echo 'Pipeline en échec : regarde les logs du stage en rouge.' }
    }
}
