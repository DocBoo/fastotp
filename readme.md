This project is a simple OTP (One-Time Password) API.

# Prepare environment

```
$ python3 -m venv .venv
$ source .venv/bin/activate
```

# Fresh Install

```
(.venv) $ pip install fastapi
(.venv) $ pip install pydantic
(.venv) $ pip install uvicorn
(.venv) $ pip install redis
(.venv) $ pip install flake8 pytest pytest-cov
(.venv) $ pip freeze > requirements.txt
```

# Install with requirements file

```
(.venv) $ pip install -r requirements.txt
```

# Tests

```
$ source ~/.venv
(.venv) $ pytest -v
```

# Launch Server 

```
$ source ~/.venv
(.venv) $ uvicorn main:app --port 8001 --reload  
```

# Test the API
Display the documentation.

```
http://127.0.0.1:8001/docs
```

# End
```
(.venv) $ deactivate
$ rm -rf .venv
```