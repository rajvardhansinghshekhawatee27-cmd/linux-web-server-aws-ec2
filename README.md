# Linux Web Server Deployment & Monitoring on AWS EC2

A hands-on DevOps project demonstrating Linux server administration, web server configuration, application deployment, reverse proxying, security, monitoring, and troubleshooting using AWS EC2.

## Architecture

Internet → AWS Security Group → Ubuntu EC2 → Nginx :80 → Python Application :8080 → systemd

## Technologies

* AWS EC2
* Ubuntu Linux
* Nginx
* Python
* systemd
* UFW
* SSH
* Git & GitHub

## What I Implemented

* Provisioned and configured an Ubuntu Linux server using AWS EC2.
* Connected to the server securely using SSH.
* Installed and configured Nginx as a web server.
* Developed and deployed a Python web application.
* Managed the application as a systemd service.
* Configured Nginx as a reverse proxy for the Python application.
* Configured AWS Security Groups and UFW firewall rules.
* Restricted the application to localhost on port 8080.
* Monitored CPU, memory, disk usage, processes, and system load.
* Analyzed Nginx and systemd logs for troubleshooting.
* Validated Nginx configuration using `nginx -t`.
* Simulated an application failure and restored the service using systemd.

## Security

* SSH access restricted through the AWS Security Group.
* HTTP traffic exposed through port 80.
* UFW configured to allow required SSH and Nginx traffic.
* Python application listens only on `127.0.0.1:8080`.
* Application port 8080 is not publicly exposed.
* AWS credentials and private SSH keys are not stored in the repository.

## Monitoring & Troubleshooting

Commands used during the project:

* `top` — real-time process and resource monitoring
* `free -h` — memory usage
* `df -h` — disk usage
* `uptime` — system uptime and load
* `ps aux` — running processes
* `systemctl` — service management
* `journalctl` — systemd logs
* `nginx -t` — Nginx configuration validation
* Nginx access and error logs for troubleshooting

### Troubleshooting Workflow

1. Check service status
2. Check processes and ports
3. Check application logs
4. Check Nginx error logs
5. Check firewall and network configuration
6. Fix the issue
7. Validate and restore the service

## Project Structure

```
linux-web-server-aws-ec2/
├── app/
│   └── app.py
├── nginx/
│   └── default.conf
├── systemd/
│   └── devops-app.service
├── .gitignore
└── README.md
```

## Live Demo

http://13.232.238.195

## Key Learning

This project provided practical experience with:

* Linux server administration
* AWS EC2
* SSH
* Nginx configuration
* Reverse proxying
* systemd service management
* UFW firewall configuration
* AWS Security Groups
* Server monitoring
* Log analysis
* Troubleshooting and service recovery

## Future Improvements

* Add HTTPS using Let's Encrypt and Certbot.
* Add application monitoring with Prometheus and Grafana.
* Automate deployment using GitHub Actions.
* Containerize the application using Docker.
