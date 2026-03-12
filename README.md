RedNet-Lab 🔴

A Custom Red Team Network Reconnaissance & Vulnerability Testing Lab

Overview

RedNet-Lab is a custom-built red team reconnaissance framework developed for learning cybersecurity concepts. The project simulates how security professionals discover network services, analyze exposed ports, identify running services, and evaluate potential web security weaknesses.

The project also includes a controlled vulnerable lab environment with intentionally insecure services, allowing safe testing without scanning external systems.

Project Architecture:

RedNet-Lab
│
├── core
│   ├── input_handler.py
│   ├── logger.py
│   └── url_parser.py
│
├── scanner
│   ├── tcp_syn_scan.py
│   ├── banner_grabber.py
│   └── web_vuln_check.py
│
├── vulnerable_apps
│   ├── flask_app
│   ├── xss_sites
│   ├── tcp_service.py
│   ├── udp_service.py
│   └── apache_sites
│
├── reports
│
└── main.py

Features:
Network Reconnaissance
TCP SYN port scanning
Multi-threaded port sanning
Custom port range scanning
Target URL to IP resolution

Service Detection:

Banner grabbing
HTTP service detection
Server header extraction

Web Security Analysis:
HTTP security header analysis
Detection of missing security headers

Logging System:
Scan results saved to report logs

Vulnerable Lab Environment:
The project includes intentionally vulnerable services for safe testing.

Service	Port	Purpose
Flask Web App	5000	Test HTTP service detection
XSS Vulnerable Site	5001	Demonstrates reflected XSS
Custom TCP Service	2222	Banner grabbing practice
UDP Service	9999	UDP scanning practice
Apache Test Site	80	Simulated web server

Technologies Used:
Python
Scapy
Socket Programming
Flask
Threading
Networking Concepts (TCP/UDP)

