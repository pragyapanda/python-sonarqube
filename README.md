# python-sonarqube

A small Python app with pytest coverage and pylint, wired up for SonarQube analysis and GitHub Actions CI.

python-sonarqube is a sample Python application that demonstrates how to integrate SonarQube for continuous code quality inspection. SonarQube is an open source platform used to analyze and measure code quality and provide continuous code inspection.


## Project Structure

```
python-sonarqube/
├── .github/workflows/ci.yml
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── utils.py
├── tests/
│   ├── __init__.py
│   ├── test_main.py
│   ├── test_utils.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── sonar-project.properties
├── run_tests.sh
├── README.md
```

### Prerequisites

- Docker
- Python 3.12
- The pinned libraries in `requirements.txt` (`pylint`, `pytest`, `pytest-cov`, `requests`)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/pragyapanda/python-sonarqube.git
   cd python-sonarqube
   ```

2. **Set up the Docker container:**
   ```bash
   docker compose up -d
   ```

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Usage

1. **Run the application:**
   ```bash
   docker build -t python-app .
   docker run -it --rm python-app
   ```

2. **Run tests and generate coverage report:**
   ```bash
   ./run_tests.sh
   ```
   This writes `coverage.xml`, which `sonar-project.properties` points SonarQube at.

3. **Analyze code with SonarQube:**
   - Open a browser and go to `http://localhost:9000`
   - Log in with the default credentials (`admin` / `admin`)
   - Create a new project and obtain the project key and token
   - Add the project key to `sonar-project.properties`
   - Run `./run_tests.sh` first so `coverage.xml` exists
   - Run the following command to analyze the project:
     ```bash
     sonar-scanner -Dsonar.host.url=http://localhost:9000 -Dsonar.token=<your_token>
     ```
   - The scanner reads the project key, source and test paths from `sonar-project.properties`.
   - CI does not run the SonarQube scan, because it needs a running server and a token. Run it locally as above.

### Run the tests

```bash
pip install -r requirements.txt
pytest --cov=app --cov-report=xml
pylint app
```

GitHub Actions runs the same three steps on every push to `main` and on every pull request.

### License

This project is licensed under the MIT License.

### Contributing

Contributions are welcome! Please feel free to submit a pull request.

### Contact

For any questions or suggestions, please open an issue or contact the project maintainer.
