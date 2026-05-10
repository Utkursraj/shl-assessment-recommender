# SHL Assessment Recommender

A FastAPI-based conversational recommender for SHL Individual Test Solutions.

## Features

- `GET /health`
- `POST /chat`
- Stateless full-conversation API
- Catalog-grounded recommendations only
- Individual Test Solution filtering
- Prompt-injection refusal
- Off-topic refusal
- Clarification for vague queries
- Refinement support
- Comparison support
- Final recommendation URL validation

## API

### Health

```bash
curl http://127.0.0.1:8000/health