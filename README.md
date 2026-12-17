# Chai Stall – Online Food Ordering Application

Chai Stall is a web-based food ordering application developed using Python and Flask. It allows customers to browse a menu, place orders and view recent orders. PostgreSQL is used to store order information.

The project demonstrates DevOps practices, including version control, continuous integration, Docker containerization, image management and multi-container deployment.

## Features

- Displays a menu of tea, coffee and snacks.
- Allows customers to place food orders.
- Calculates the total order price automatically.
- Stores customer orders in a PostgreSQL database.
- Displays recently placed orders.
- Provides a health-check endpoint for application monitoring.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Flask | Web application framework |
| PostgreSQL | Database management |
| Git | Version control |
| GitHub | Source code repository |
| GitHub Actions | Continuous Integration |
| Docker | Application containerization |
| Docker Hub | Docker image registry |
| Docker Scout | Vulnerability scanning |
| Docker Compose | Multi-container deployment |

## Project Structure

```text
ChaiStall/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
├── README.md
│
├── templates/
│   └── index.html
│
└── .github/
    └── workflows/
        └── build.yml
```

## Application Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ChaiStall.git
cd ChaiStall
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

The application requires a running PostgreSQL database.

Configure the following environment variables:

```text
DB_HOST=localhost
DB_NAME=chaistall
DB_USER=chaiuser
DB_PASSWORD=chaipass
DB_PORT=5432
```

Start the application:

```bash
python app.py
```

Access the application at:

http://localhost:5000

## Git Workflow

The project uses Git branches to manage feature development.

Example feature branch:

```bash
git checkout -b feature/add-chocolate-chai
```

After implementing changes:

```bash
git add .
git commit -m "Add Chocolate Chai to menu"
git push origin feature/add-chocolate-chai
```

A Pull Request is created on GitHub to merge the feature branch into the main branch.

## Continuous Integration – GitHub Actions

A GitHub Actions workflow is configured in:

`.github/workflows/build.yml`

The workflow automatically executes when code is pushed or a Pull Request is created.

The pipeline performs the following operations:

1. Checks out the repository.
2. Sets up Python.
3. Installs application dependencies.
4. Verifies Python syntax.
5. Checks whether the Flask application can be imported successfully.

## Docker Containerization

The application is packaged using a Dockerfile.

Build the Docker image:

```bash
docker build -t chai-stall:v1 .
```

Run the container with the required database environment and network configuration.

## Docker Hub

The Docker image is published to Docker Hub.

**Docker Hub Repository:**  
https://hub.docker.com/r/anamayasaraogi/chai-stall

**Image Tag:** `v1`

Pull the image:

```bash
docker pull anamayasaraogi/chai-stall:v1
```

## Docker Scout Security Analysis

Docker Scout is used to examine the Docker image for known vulnerabilities.

Commands used:

```bash
docker scout quickview anamayasaraogi/chai-stall:v1
```

```bash
docker scout cves anamayasaraogi/chai-stall:v1
```

The scan provides vulnerability classifications, security policy results and recommendations for improving image security.

## Docker Compose Deployment

Docker Compose is used to deploy the Flask application and PostgreSQL database together.

The configuration includes:

- Flask application container.
- PostgreSQL database container.
- Dedicated bridge network for container communication.
- Named volume for persistent database storage.
- Database health checks and startup dependency management.

Start the application:

```bash
docker compose up -d
```

Check running containers:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs web
```

Stop the containers:

```bash
docker compose down
```

Access the application:

http://localhost:5000

## Database Persistence

PostgreSQL data is stored in a named Docker volume called `chai-data`.

This ensures that database records remain available even when containers are stopped and recreated, provided the volume is not deleted.

## Conclusion

The Chai Stall project demonstrates the implementation of a basic DevOps workflow using Git, GitHub, GitHub Actions, Docker, Docker Hub, Docker Scout and Docker Compose. It combines application development with automated build verification, containerization, security analysis and database-backed deployment.