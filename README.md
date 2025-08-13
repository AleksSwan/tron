# Tron Microservice
=======================


A FastAPI microservice for interacting with the Tron blockchain.


## Overview
------------


This project provides a RESTful API for retrieving information from the Tron blockchain. It uses the Tronpy library to interact with the blockchain and FastAPI to provide a scalable and efficient API.


## Dependencies
---------------


* FastAPI
* Uvicorn
* Tronpy
* SQLAlchemy
* Pydantic
* Pytest


## Installation
---------------


To install the project dependencies, run the following command:


```bash
pip install -r pyproject.toml
```


## Running the API
------------------


To run the API, use the following command:


```bash
uvicorn app.main:api --host 0.0.0.0 --port 8000
```


## API Endpoints
----------------


The API provides the following endpoints:


* `POST /tron-info`: Fetches address data, persists it, and returns all fields.
* `GET /requests`: Retrieves a paginated list of recent queries.


## Testing
---------


To run the tests, use the following command:


```bash
pytest
```


## License
--------


This project is licensed under the MIT License.


## Acknowledgments
---------------


* Tronpy library for interacting with the Tron blockchain.
* FastAPI for providing a scalable and efficient API.