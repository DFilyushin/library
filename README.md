# Library #

![favicon-32x32](https://user-images.githubusercontent.com/5266873/57717064-93544b80-76a4-11e9-8371-8b0b49766c5c.png) Web application based on React, Python, Flask for creating FB2 books library from the lib.rus.ec zip-archives.

# About #

The lib.rus.ec is a free library distributed by zip-archives on the torrents. This code creates a web application for viewing and downloading books in the FB2 format.
This code processes all zip-files and extracts coverpages and additional information. Extracted info get stored into the mongo database for fast access.
Back-end code will work as a REST service and can be accessed by bots, web applications, and other services.


# Librusec library #

Librusec library store fb2 library in zip archive.

All zip file indexed in index inpx-file with structure:
AUTHOR;GENRE;TITLE;SERIES;SERNO;FILE;SIZE;LIBID;DEL;EXT;DATE;LANG;LIBRATE;KEYWORDS;

# Requirements #

* MongoDB 4.4 or later.

* Redis

* Python 3.11 or later.

* Flask, FastAPI and Gunicorn. See `requirements.txt` for the pinned versions.

* Node.js 22.12 or later.

* Yarn Classic 1.22.22.

# Install back-end #

1. create a virtual environment with Python 3.11 or later. Recreate an existing environment if it uses an older Python.

2. pip install -r requirements.txt

3. set settings

4. run tools/loader

5. install nginx with ./deploy/library.nginx

6. setup Systemd with ./deploy/library.service

For local development, run Flask with `python run.py` or FastAPI with
`python main.py` on port 8080. Both use the settings selected by `FLASK_ENV`
(`dev` by default). FastAPI serves the migrated author routes and passes the
other routes to the Flask application. Its author routes accept
`MONGO_HOST`, `MONGO_PORT`, `MONGO_DB`, `MONGO_USER` and `MONGO_PASS`
overrides through the environment or a root `.env` file.

# Install front-end

1. cd web

2. yarn install --frozen-lockfile

3. Run `yarn start` for local development or `yarn build` for deployment.
   The production build is written to `web/build`.
