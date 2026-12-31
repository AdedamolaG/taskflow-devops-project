# TaskFlow – Dockerized Task Manager

TaskFlow is a simple task management web application built with Python and Flask. It allows users to create, view, edit, complete, and delete tasks.

This project demonstrates practical DevOps skills, including Docker containerization, application health checks, deployment verification, troubleshooting, and CI/CD automation.

## Features

- Create new tasks
- View all tasks
- Edit existing tasks
- Mark tasks as completed
- Delete tasks
- Application health endpoint (`/health`)
- Docker containerization
- Automated Docker health checks

## Technologies Used

- Python 3.14
- Flask
- Docker
- Git and GitHub
- GitHub Actions (planned)

## Project Structure

```text
task-manager/
├── app.py
├── Dockerfile
├── requirements.txt
└── README.md
```

## Running Locally

1. Clone the repository:

```bash
git clone https://github.com/AdedamolaG/taskflow-devops-project.git
cd taskflow-devops-project
```

2. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Start the application:

```bash
python app.py
```

5. Open `http://127.0.0.1:5000` in your browser.

## Running with Docker

1. Build the Docker image:

```bash
sudo docker build -t taskflow .
```

2. Start the container:

```bash
sudo docker run -d -p 5000:5000 --name taskflow-app taskflow
```

3. Open `http://127.0.0.1:5000`.

## Health Checks

TaskFlow includes a `/health` endpoint that returns:

```json
{
  "status": "healthy"
}
```

Docker performs automatic health checks using this endpoint.

The health check is configured to:

- Run every 30 seconds.
- Allow 3 seconds for each check.
- Allow a 5-second startup period.
- Mark the container unhealthy after 3 consecutive failures.

Check container health with:

```bash
sudo docker ps
```

Or inspect the health status directly:

```bash
sudo docker inspect --format='{{.State.Health.Status}}' taskflow-app
```

## Logs and Troubleshooting

View application container logs with:

```bash
sudo docker logs taskflow-app
```

Follow logs in real time with:

```bash
sudo docker logs -f taskflow-app
```
## Failure Testing and Troubleshooting

A controlled startup failure was simulated using a temporary Docker
container without modifying the main application.

### Test performed
A Python RuntimeError was deliberately triggered during container startup.

### Observed result
- Container status: Exited (1)
- Docker logs displayed a Python traceback.
- The error message identified the simulated RuntimeError.

### Diagnosis
The container stopped because its main Python process encountered
an unhandled exception.

### Resolution
The temporary failed container was removed after inspecting its logs.
The original TaskFlow container remained running and healthy.

### Key learning
Docker exit codes and container logs help identify application
startup failures and support troubleshooting.

## Project Status

### Completed
- [x] Built a Flask-based Task Manager application with full CRUD functionality.
- [x] Implemented an application health endpoint (`/health`).
- [x] Dockerized the application.
- [x] Configured Docker health checks.
- [x] Built and ran the Docker container successfully.
- [x] Created automated tests using pytest.
- [x] Implemented a GitHub Actions CI pipeline.
- [x] Automated Python syntax checks, application tests, and Docker image builds.
- [x] Performed controlled container failure testing.
- [x] Inspected Docker logs and identified the simulated application failure.

### In Progress
- [ ] Deploy the application to an AWS EC2 test environment.
- [ ] Implement deployment verification and release checks.
- [ ] Document monitoring, troubleshooting, and rollback procedures.

### Future Improvements
- [ ] Introduce persistent storage using a database.
- [ ] Implement automated deployment through CI/CD.
- [ ] Explore container image publishing to a container registry.

## Author

**Adedamola Olaoye**
Cloud and DevOps Engineer

[GitHub Profile](https://github.com/AdedamolaG)