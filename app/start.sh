#!/bin/bash
set -e

export FLASK_APP=app.app
export FLASK_ENV=development

# Run DB create and seed commands
flask db_create
flask db_seed

# Start the Flask app
python -m app.app