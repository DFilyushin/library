#!/bin/sh

set -e

library="/var/www/library"
service="library.service"
frontend="/var/www/library/web"
webuser="www-data"
venv="/var/www/library/venv/bin/python"

git pull origin

"${venv}" -m pip install -r requirements.txt
rsync --exclude '*_settings.py' ./*.py "${library}/"
rsync -r --exclude '__pycache__/' --exclude '*.pyc' \
    ./connection_manager ./containers ./core ./dao ./dto \
    ./endpoints ./handlers ./helpers ./tools "${library}/"

chown -R ${webuser}:${webuser} ${library}/

cd ./web/

yarn install --frozen-lockfile --production=false
yarn build

# copy frontend to web-dir & set access right to webuser
cp -R ./build ${frontend}
chown -R ${webuser}:${webuser} ${frontend}/


# reload cache
${venv} /var/www/library/cache_reload.py


# restart service & check state
systemctl restart "${service}"
systemctl -q is-active "${service}"
echo "Library Running"

