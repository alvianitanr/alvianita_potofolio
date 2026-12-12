FROM php:8.2-apache

RUN apt-get update \
    && apt-get install -y --no-install-recommends mariadb-server mariadb-client \
    && rm -rf /var/lib/apt/lists/* \
    && docker-php-ext-install mysqli

# Initialize MariaDB data directory and bake schema into the image (embedded DB)
COPY init.sql /docker-entrypoint-initdb.d/init.sql
RUN mkdir -p /run/mysqld /var/lib/mysql \
    && chown -R mysql:mysql /run/mysqld /var/lib/mysql \
    && mariadb-install-db --user=mysql --datadir=/var/lib/mysql > /dev/null \
    && if command -v mariadbd >/dev/null 2>&1; then DBBIN=mariadbd; else DBBIN=mysqld; fi \
    && $DBBIN --user=mysql --datadir=/var/lib/mysql --socket=/run/mysqld/mysqld.sock --bind-address=127.0.0.1 & \
       pid="$!"; \
       for i in $(seq 1 30); do \
         if command -v mariadb-admin >/dev/null 2>&1; then mariadb-admin ping --socket=/run/mysqld/mysqld.sock --silent 2>/dev/null && break; \
         else mysqladmin ping --socket=/run/mysqld/mysqld.sock --silent 2>/dev/null && break; fi; \
         sleep 1; \
       done; \
       if command -v mariadb >/dev/null 2>&1; then mariadb --socket=/run/mysqld/mysqld.sock < /docker-entrypoint-initdb.d/init.sql; \
       else mysql --socket=/run/mysqld/mysqld.sock < /docker-entrypoint-initdb.d/init.sql; fi; \
       if command -v mariadb-admin >/dev/null 2>&1; then mariadb-admin --socket=/run/mysqld/mysqld.sock shutdown; \
       else mysqladmin --socket=/run/mysqld/mysqld.sock shutdown; fi; \
       wait "$pid" || true

# Copy web app (portfolio + PHP backend)
COPY portofolio_v/ /var/www/html/
RUN chown -R www-data:www-data /var/www/html

COPY docker-entrypoint.sh /usr/local/bin/docker-entrypoint.sh
RUN sed -i 's/\r$//' /usr/local/bin/docker-entrypoint.sh \
    && chmod +x /usr/local/bin/docker-entrypoint.sh

EXPOSE 80

ENTRYPOINT ["docker-entrypoint.sh"]