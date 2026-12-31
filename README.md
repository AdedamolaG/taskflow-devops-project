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

## Current Project Status

- [x] Flask application and CRUD functionality
- [x] Application health endpoint
- [x] Dockerfile and image build
- [x] Container deployment
- [x] Automated Docker health checks
- [ ] Failure testing and troubleshooting documentation
- [ ] GitHub Actions CI/CD pipeline

## Future Improvements

- Automated testing
- CI/CD workflow with GitHub Actions
- Docker image publishing
- Deployment to a cloud test environment
- Persistent task storage using a database

## Author

**Adedamola Olaoye**
Cloud and DevOps Engineer

[GitHub Profile](https://github.com/AdedamolaG)