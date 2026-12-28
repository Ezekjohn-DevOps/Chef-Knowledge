# Chef-Knowledge

A practice web app for ordering Appetizer Platters, Continental Mains
Platters, Bulk Native Soups and Natural Fresh Fruit Juices, and for booking
a private chef.

## Built with

Python, Flask, SQLite, Gunicorn, Nginx, Docker and Docker Compose.

## Project structure

- `monolith/`: the main app, with the order and booking form
- `backend/`: practice API that returns cooking tips
- `frontend/`: practice web page served by Nginx
- `nginx/`: reverse proxy config for the Ubuntu server
- `.github/workflows/`: automated build and tests

## Run the main app

```
cp .env.example .env
docker compose up -d --build monolith
```

Open http://localhost:9001

## Optional: serve it through Nginx on port 9000

```
sudo cp nginx/Chef-Knowledge.conf /etc/nginx/conf.d/
sudo nginx -t && sudo systemctl restart nginx
```

## Optional: frontend and backend practice

Stop the Nginx service first, because both use port 9000.

```
sudo systemctl stop nginx
docker compose up -d --build frontend backend
```

## Run the tests

```
docker compose run --rm monolith pytest
```
## Run as appuser

- After running monolith with Gunicorn, then I run container as non-root user.

- Improved the Docker image by pinning dependencies and running the app as a non-root user.

## What I learned

- **Port mapping:** in `9001:5000`, port 9001 on my machine forwards to
  port 5000 in the container.
- **Data persistence:** a Docker volume keeps orders when a container is
  recreated.
- **Dependency pinning:** a build failed when pip fell back to very old
  Flask versions. Pinning versions in the backend fixed it.
- **Troubleshooting:** Linux is case-sensitive, and files such as
  `docker-compose.yaml` must be in the right folder.

## Limitations and next steps

- Orders are saved but no notification is sent, and there is no payment.
- Add HTTPS before any public use.
- Move the order form into the frontend and backend.
