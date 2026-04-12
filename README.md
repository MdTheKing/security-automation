# SIEM Log Correlation Lab

This project simulates a basic SIEM (Security Information and Event Management) system that analyzes logs, correlates events, and identifies potential security threats.

## Overview

The system processes log data, extracts key indicators, and applies detection logic to identify suspicious behavior such as brute-force attempts, abnormal IP activity, and repeated failures.

## Components

- parser.py → Parses raw logs and extracts relevant fields (IP, timestamps, actions)
- ip_lookup.py → Performs basic IP reputation analysis
- detection_engine.py → Applies rule-based detection logic
- auto_investigate.py → Simulates automated response or investigation workflow
- log.txt → Sample log file used for testing

## How It Works

1. Log data is ingested from a file
2. Parser extracts structured information
3. IP lookup checks for suspicious sources
4. Detection engine applies correlation rules
5. System flags suspicious patterns for investigation

## Example Detection Scenarios

- Multiple failed login attempts from same IP
- Access attempts from unknown or suspicious IPs
- Unusual activity patterns in short time window

## Limitations

- Rule-based detection only (no machine learning)
- Limited dataset (single log file)
- No real-time log ingestion
- Basic correlation logic

## Future Improvements

- Real-time log ingestion pipeline
- Integration with external threat intelligence feeds
- Advanced correlation using behavioral patterns
- Dashboard for visualization of alerts
