# AI Email Environment

## Overview
This project simulates a real-world email classification system where an AI agent classifies emails into spam, support, or sales.

## Environment
- reset(): initializes task
- step(action): returns next state, reward, done

## Tasks
- Easy: spam detection
- Medium: support queries
- Hard: business/sales emails

## Reward System
- Correct: 1.0
- Partial: 0.5
- Wrong: 0.0

## Run
python run.py

## Docker
docker build -t openenv .
docker run openenv