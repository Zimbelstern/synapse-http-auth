# synapse-http-auth
Password auth provider module for matrix synapse

## Installation
In your synapse environment, install with pip:

```pip install synapse-http-auth/```

Add the following to your homeserver.yaml:

```
modules:
  - module: synapse_http_auth.HttpAuthProvider
    config:
      http_url: https://auth.example.com/api/check_password
```

The module sends a POST request to the API at 'http_url' with data fields 'user' and 'pass' and expects plaintext 'true' in case of correct credentials.