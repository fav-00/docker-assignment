# Stopwatch Application – Docker Compose

## Overview

This project is a web-based clock application built with Python and Flask. It provides three main features:

- **Digital Clock:** Displays the current time and date.
- **Stopwatch:** Allows users to start, pause, and reset a stopwatch.
- **Timer:** Allows users to set a countdown duration, pause it, and reset it.

The application is containerized using Docker. Docker Compose manages the application and Nginx services.

## Docker Hub Repository

**Docker Image:** [fav010/monolith-stopwatch](https://hub.docker.com/r/fav010/monolith-stopwatch)

To pull the image from Docker Hub:

```bash
docker pull fav010/monolith-stopwatch:latest

## Technologies Used

- Python 3.12
- Flask
- Gunicorn
- Docker
- Docker Compose
- Nginx

## Project Architecture

The application runs using two Docker services:

1. **Stopwatch:** Runs the Flask application using Gunicorn on port 5000.
2. **Nginx:** Acts as a reverse proxy and receives external HTTP requests on port 80 before forwarding them to the Flask application.

The application is accessible through:

`http://localhost:8080`

## Project Structure

```text
monolith/
├── app.py
├── requirements.txt
├── Dockerfile
├── compose.yaml
├── .dockerignore
└── nginx/
    └── default.conf
└── screenshots/
    ├── docker-images.png
    ├── dockerhub-repository.png
    ├── docker-volumes.png
    ├── docker-network.png
    └── docker-compose.png
README.md/
```

## Building and Running the Application

### 1. Clone the repository

```bash
git clone <YOUR-GITHUB-REPOSITORY-URL>
cd monolith
```

### 2. Build and start the containers

```bash
docker compose up --build -d
```

This command builds the Flask application image, creates the required network and volume, and starts both services in the background.

### 3. Check the running containers

```bash
docker compose ps
```

### 4. Access the application

Open your browser and visit:

`http://localhost:8080`

### 5. Stop the application

```bash
docker compose down
```

This stops and removes the containers and Compose-created network. The named volume is retained.

## Docker Volume and Data Persistence

Docker volumes provide persistent storage outside the lifecycle of a container.

This project uses a named volume called `stopwatch_data`, mounted inside the Flask container at:

`/app/data`

The volume stores Gunicorn access and error logs:

- `access.log`
- `error.log`

The volume is configured in Docker Compose:

```yaml
volumes:
  - stopwatch_data:/app/data
```

This ensures that log files remain available even when containers are removed and recreated.

To inspect the volume:

```bash
docker volume inspect monolith_stopwatch_data
```

To view the logs inside the application container:

```bash
docker exec stopwatch-container ls -l /app/data
```

To read the access log:

```bash
docker exec stopwatch-container cat /app/data/access.log
```

**Important:** Running `docker compose down` does not delete the named volume. To remove the volume as well, use:

```bash
docker compose down -v
```

## Docker Networking and Container Communication

The application uses a custom Docker bridge network named `stopwatch-network`.

Both the Flask application and Nginx containers are connected to this network.

Nginx communicates with the Flask application using the Compose service name:

`http://stopwatch:5000`

The communication flow is:

1. A user visits `http://localhost:8080`.
2. Nginx receives the request on port 80.
3. Nginx forwards the request to the `stopwatch` service on port 5000.
4. Gunicorn serves the Flask application.
5. The response is returned through Nginx to the user's browser.

The custom network allows the containers to communicate internally without exposing the Flask application's port directly to the host.

To inspect the network:

```bash
docker network ls
```

To inspect the network configuration:

```bash
docker network inspect monolith_stopwatch-network
```

## Docker Compose Services

The Compose configuration defines two services:

| Service | Purpose |
|---|---|
| stopwatch | Builds and runs the Flask application using Gunicorn. |
| nginx | Acts as a reverse proxy and exposes the application on port 8080. |

Docker Compose also defines:

- **Named volume:** `stopwatch_data` for persistent application logs.
- **Custom bridge network:** `stopwatch-network` for communication between containers.
- **Restart policy:** `unless-stopped` to restart containers unless explicitly stopped.

## What I Learned

Through this project, I learned how to:

- Containerize a Python Flask application using Docker.
- Build Docker images using a Dockerfile.
- Use Gunicorn to serve a Flask application.
- Configure Nginx as a reverse proxy.
- Use Docker Compose to manage multiple services.
- Create and use Docker named volumes for persistent storage.
- Configure custom bridge networks for container communication.
- Inspect Docker images, containers, volumes, and networks.
- Verify data persistence after recreating containers.

## Application Access

**Local URL:** `http://localhost:8080`

**Docker Compose commands:**

```bash
docker compose up --build -d
docker compose ps
docker compose down
```
