# IST105 Assignment 9 – Cisco DNA Center Network Automation

## Overview
Django web app that uses Cisco DNA Center REST API to:
- Authenticate and display auth token
- List network devices
- Display interface details for a device IP

MongoDB (on separate EC2) is used to log:
- Timestamp
- Action
- Device IP (if applicable)
- Success/failure and message

## Setup

1. Create two EC2 instances (Amazon Linux 2):
   - WebServer-EC2 (Django app)
   - MongoDB-EC2 (MongoDB)

2. On MongoDB-EC2:
   - Install MongoDB and ensure it listens on 27017.
   - Security group: allow 27017 only from WebServer-EC2 private IP.

3. On WebServer-EC2:
   - `sudo yum install -y python3 git`
   - `python3 -m venv venv && source venv/bin/activate`
   - `pip install -r requirements.txt`

4. Configure:
   - `dnac_config.py` with Cisco DNAC sandbox credentials
   - `dna_center_cisco/mongo_logger.py` with MongoDB private IP

5. Run:
   - `python manage.py migrate`
   - `python manage.py runserver 0.0.0.0:8000`

Access in browser via `http://WEB_PUBLIC_IP:8000/`.
